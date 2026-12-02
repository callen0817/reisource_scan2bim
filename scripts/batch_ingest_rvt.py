# -*- coding: utf-8 -*-
"""
reisource_scan2bim — Safe Batch Revit (.rvt) Ground-Truth Ingestion Runner
Safely extracts ground-truth architectural, structural, MEP, and linked point-cloud
metadata from Autodesk Revit (.rvt) files in ACCDocs / OneDrive without EVER modifying
or locking the original cloud files:
1. Hydrates & copies each `.rvt` to a local temporary staging directory
2. Immediately dehydrates the source cloud `.rvt` (`attrib +U -P`) so 0 MB stays cached
3. Runs `pyrevit run scripts/extract_rvt_gt_pyrevit.py --models=... --revit=<year> --purge`
   in a single Revit session across the staged batch
4. Deletes the temporary `.rvt` staging copies immediately after extraction
5. Merges all extracted `*_rvt_gt.json` stats into `data/learned_priors_corpus.json`
"""

import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from scripts.process_scan_bundle import _ensure_file_hydrated, free_cloud_cache

EXTRACT_SCRIPT = os.path.join(REPO_ROOT, "scripts", "extract_rvt_gt_pyrevit.py")
DEFAULT_ACCDOCS_ROOT = r"C:\Users\ChristopherAllen\DC\ACCDocs\ReiSource"


def _safe_slug(name):
    out = []
    for ch in str(name).lower():
        out.append(ch if ch.isalnum() else "_")
    slug = "".join(out)
    while "__" in slug:
        slug = slug.replace("__", "_")
    return slug.strip("_") or "revit_model"


def discover_accdocs_rvts(acc_root=DEFAULT_ACCDOCS_ROOT, projects_filter=None, max_per_project=4):
    """Discovers `.rvt` models inside `02_OUTPUT VDC` / `03_OUTPUT VDC` of ACCDocs projects."""
    found = []
    if not os.path.isdir(acc_root):
        return found
    proj_dirs = sorted(
        d for d in os.listdir(acc_root)
        if os.path.isdir(os.path.join(acc_root, d))
    )
    for proj in proj_dirs:
        if projects_filter and not any(f.lower() in proj.lower() for f in projects_filter):
            continue
        p_full = os.path.join(acc_root, proj)
        pf = os.path.join(p_full, "Project Files")
        search_root = pf if os.path.isdir(pf) else p_full
        vdc_dirs = [
            os.path.join(search_root, d)
            for d in os.listdir(search_root)
            if os.path.isdir(os.path.join(search_root, d)) and "output" in d.lower() and "vdc" in d.lower()
        ]
        if not vdc_dirs:
            continue
        proj_rvts = []
        for vd in vdc_dirs:
            for curr, dirnames, filenames in os.walk(vd):
                # Skip backup/archive/temp folders
                dirnames[:] = [
                    d for d in dirnames
                    if not any(k in d.lower() for k in ("backup", "_archive", "archive", "temp", "old"))
                ]
                for fn in filenames:
                    if not fn.lower().endswith(".rvt"):
                        continue
                    # Skip Revit incremental backup files like model.0001.rvt
                    stem = os.path.splitext(fn)[0]
                    parts = stem.rsplit(".", 1)
                    if len(parts) == 2 and parts[1].isdigit() and len(parts[1]) == 4:
                        continue
                    proj_rvts.append(os.path.join(curr, fn))
        proj_rvts.sort()
        for rvt in proj_rvts[:max_per_project]:
            found.append({"project": proj, "rvt": rvt})
    return found


def run_rvt_batch(rvt_entries, out_dir, revit_year="2027", chunk_size=8, free_source_space=True):
    """
    Stages copies of `rvt_entries` in chunks of `chunk_size` in %TEMP%, runs pyRevit
    extraction per chunk, deletes temp copies, and returns list of extracted JSON paths.
    """
    os.makedirs(out_dir, exist_ok=True)
    extracted_jsons = []

    for start in range(0, len(rvt_entries), chunk_size):
        chunk = rvt_entries[start : start + chunk_size]
        stage_dir = tempfile.mkdtemp(prefix="s2b_rvt_stage_")
        staged_paths = []
        try:
            print(f"\n=== Staging chunk {start // chunk_size + 1} ({len(chunk)} RVT models) ===", flush=True)
            for entry in chunk:
                src = entry["rvt"]
                proj = entry.get("project", "")
                if not os.path.isfile(src):
                    print(f"  [Skip] Missing: {src}", flush=True)
                    continue
                base_stem = os.path.splitext(os.path.basename(src))[0]
                uniq_name = _safe_slug(f"{proj}_{base_stem}" if proj and proj.lower() not in base_stem.lower() else base_stem)
                expected_json = os.path.join(out_dir, f"{uniq_name}_rvt_gt.json")
                if os.path.isfile(expected_json):
                    print(f"  [Cached] Already extracted: {uniq_name}_rvt_gt.json", flush=True)
                    extracted_jsons.append(expected_json)
                    continue

                dst = os.path.join(stage_dir, f"{uniq_name}.rvt")
                print(f"  Staging: {os.path.basename(src)} -> {uniq_name}.rvt", flush=True)
                try:
                    _ensure_file_hydrated(src)
                    shutil.copy2(src, dst)
                    staged_paths.append(dst)
                except Exception as exc:
                    print(f"  [Warn] Could not stage {os.path.basename(src)}: {exc}", flush=True)
                finally:
                    if free_source_space:
                        free_cloud_cache(src)

            if staged_paths:
                list_file = os.path.join(stage_dir, "models.txt")
                with open(list_file, "w", encoding="ascii", errors="ignore") as f:
                    for sp in staged_paths:
                        f.write(sp + "\n")

                env = os.environ.copy()
                env["S2B_OUT_DIR"] = os.path.abspath(out_dir)
                cmd = [
                    "pyrevit", "run",
                    EXTRACT_SCRIPT,
                    f"--models={list_file}",
                    f"--revit={revit_year}",
                    "--purge",
                ]
                print(f"  Launching Revit {revit_year} via pyrevit run ({len(staged_paths)} models)...", flush=True)
                t0 = time.time()
                res = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=600)
                print(f"  Revit finished in {time.time() - t0:.1f}s (exit={res.returncode})", flush=True)
                for sp in staged_paths:
                    slug = _safe_slug(os.path.splitext(os.path.basename(sp))[0])
                    jp = os.path.join(out_dir, f"{slug}_rvt_gt.json")
                    st_p = os.path.join(out_dir, f"{slug}_status.txt")
                    if os.path.isfile(jp):
                        extracted_jsons.append(jp)
                        with open(st_p, "r", encoding="utf-8") as sf:
                            print(f"    [OK] {slug}: {sf.read().strip()}", flush=True)
                    elif os.path.isfile(st_p):
                        with open(st_p, "r", encoding="utf-8") as sf:
                            print(f"    [ERR] {slug}: {sf.read().splitlines()[0]}", flush=True)
                    else:
                        print(f"    [MISS] {slug}: no output written", flush=True)
        finally:
            shutil.rmtree(stage_dir, ignore_errors=True)
            print(f"  Cleaned temporary staging folder: {stage_dir}", flush=True)

    return sorted(set(extracted_jsons))


def main():
    parser = argparse.ArgumentParser(description="Safe batch Revit (.rvt) ground-truth extractor.")
    parser.add_argument("--acc-root", default=DEFAULT_ACCDOCS_ROOT, help="ACCDocs ReiSource root")
    parser.add_argument("--projects", nargs="*", help="Filter project folder names (substring match)")
    parser.add_argument("--out-dir", required=True, help="Directory for extracted *_rvt_gt.json files")
    parser.add_argument("--revit", default="2027", help="Revit version year (e.g. 2025, 2026, 2027)")
    parser.add_argument("--chunk-size", type=int, default=8, help="Models per Revit session")
    parser.add_argument("--max-per-project", type=int, default=4, help="Max RVT models per project")
    args = parser.parse_args()

    entries = discover_accdocs_rvts(
        acc_root=args.acc_root,
        projects_filter=args.projects,
        max_per_project=args.max_per_project,
    )
    print(f"Discovered {len(entries)} RVT model(s) across matching projects.")
    jsons = run_rvt_batch(entries, out_dir=args.out_dir, revit_year=args.revit, chunk_size=args.chunk_size)
    print(f"\nCompleted RVT extraction: {len(jsons)} JSON(s) in {args.out_dir}")


if __name__ == "__main__":
    main()
