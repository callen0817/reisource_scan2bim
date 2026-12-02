# -*- coding: utf-8 -*-
"""
reisource_scan2bim — Ground-Truth IFC Corpus Ingestion & Architectural Prior Learner
Ingests real Revit/IFC ground-truth BIM models to extract empirical distributions for:
- Wall thicknesses (exterior vs interior) & wall heights
- Door widths & heights
- Window widths, heights, and sill heights
- Structural column & beam cross-section dimensions
- Floor slab thicknesses & story-to-story elevations

Outputs `data/learned_priors_corpus.json`, automatically consumed by
`core/learned_architectural_priors.py`, `core/walls_engine.py`, and `core/spatial_extractor.py`.
"""

import argparse
import datetime
import json
import math
import os
import sys
import numpy as np
import ifcopenshell
import ifcopenshell.util.element
import ifcopenshell.util.placement
import ifcopenshell.util.unit

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)
DEFAULT_OUT = os.path.join(REPO_ROOT, "data", "learned_priors_corpus.json")
DEFAULT_INVENTORY = os.path.join(REPO_ROOT, "data", "project_archive_inventory.json")


def _extract_profile_dims(elem, scale):
    """Extracts (dim_a, dim_b, depth) in meters from IfcExtrudedAreaSolid representations."""
    rep = getattr(elem, "Representation", None)
    if not rep:
        return None
    for sr in getattr(rep, "Representations", []) or []:
        for item in getattr(sr, "Items", []) or []:
            if item.is_a("IfcExtrudedAreaSolid"):
                depth = float(item.Depth) * scale
                prof = item.SweptArea
                if prof.is_a("IfcRectangleProfileDef"):
                    return (float(prof.XDim) * scale, float(prof.YDim) * scale, depth)
                if prof.is_a("IfcCircleProfileDef"):
                    d = 2.0 * float(prof.Radius) * scale
                    return (d, d, depth)
                if prof.is_a("IfcIShapeProfileDef"):
                    return (float(prof.OverallWidth) * scale, float(prof.OverallDepth) * scale, depth)
                if prof.is_a("IfcArbitraryClosedProfileDef"):
                    curve = getattr(prof, "OuterCurve", None)
                    if curve and curve.is_a("IfcPolyline") and getattr(curve, "Points", None):
                        pts = np.array([[float(c) * scale for c in p.Coordinates[:2]] for p in curve.Points], dtype=float)
                        if len(pts) >= 3:
                            span = pts.max(axis=0) - pts.min(axis=0)
                            return (float(span[0]), float(span[1]), depth)
    return None


def _extract_wall_thickness_and_height(wall, scale):
    """Returns (thickness_m, height_m, is_external) for an IfcWall/IfcWallStandardCase."""
    thk = None
    height = None
    is_ext = None

    # 1. Check Pset_WallCommon & BaseQuantities
    try:
        psets = ifcopenshell.util.element.get_psets(wall)
        wc = psets.get("Pset_WallCommon") or {}
        if "IsExternal" in wc and wc["IsExternal"] is not None:
            is_ext = bool(wc["IsExternal"])
        for qname in ("Qto_WallBaseQuantities", "BaseQuantities"):
            q = psets.get(qname) or {}
            if thk is None and q.get("Width"):
                thk = float(q["Width"]) * scale
            if height is None and q.get("Height"):
                height = float(q["Height"]) * scale
    except Exception:
        pass

    # 2. Check material layer set thickness (most reliable in Revit IFC exports)
    if thk is None:
        try:
            mat = ifcopenshell.util.element.get_material(wall)
            if mat is not None:
                layer_set = getattr(mat, "ForLayerSet", None) or (mat if mat.is_a("IfcMaterialLayerSet") else None)
                if layer_set and getattr(layer_set, "MaterialLayers", None):
                    total = sum(float(l.LayerThickness) * scale for l in layer_set.MaterialLayers if l.LayerThickness)
                    if 0.04 <= total <= 1.20:
                        thk = total
        except Exception:
            pass

    # 3. Fallback to ExtrudedAreaSolid footprint
    dims = _extract_profile_dims(wall, scale)
    if dims is not None:
        dx, dy, dz = dims
        if thk is None:
            cand = min(dx, dy)
            if 0.04 <= cand <= 1.20:
                thk = cand
        if height is None and 0.3 <= dz <= 12.0:
            height = dz

    # Heuristic fallback for IsExternal from Type/Name
    if is_ext is None:
        label = f"{getattr(wall, 'Name', '') or ''} {getattr(wall, 'ObjectType', '') or ''}".lower()
        if any(k in label for k in ("exterior", "ext ", "ext_", "demising", "facade", "masonry", "cmu", "brick")):
            is_ext = True
        elif any(k in label for k in ("interior", "int ", "int_", "partition", "stud", "gwb", "furring")):
            is_ext = False

    if thk is not None and not (0.04 <= thk <= 1.00):
        thk = None
    if height is not None and not (0.40 <= height <= 10.0):
        height = None
    return thk, height, is_ext


def _find_modes(values, bin_width=0.012, min_separation=0.025, top_k=8):
    """Finds prominent modes in a 1D metric distribution."""
    arr = np.asarray(values, dtype=float)
    if len(arr) < 3:
        return [round(float(v), 3) for v in sorted(set(np.round(arr, 3)))]
    vmin, vmax = float(arr.min()), float(arr.max())
    if vmax - vmin < bin_width:
        return [round(float(np.median(arr)), 3)]
    bins = max(5, int(math.ceil((vmax - vmin) / bin_width)))
    hist, edges = np.histogram(arr, bins=bins, range=(vmin, vmax))
    centers = 0.5 * (edges[:-1] + edges[1:])
    modes = []
    for idx in np.argsort(hist)[::-1]:
        if hist[idx] < max(2, int(0.02 * len(arr))):
            break
        c = float(centers[idx])
        if all(abs(c - m) >= min_separation for m in modes):
            near = arr[np.abs(arr - c) <= bin_width]
            modes.append(round(float(np.median(near)) if len(near) else c, 3))
        if len(modes) >= top_k:
            break
    return sorted(modes)


def _summarize(values, bin_width=0.015, min_sep=0.03, top_k=8):
    arr = np.asarray(values, dtype=float)
    if len(arr) == 0:
        return {"count": 0}
    return {
        "count": int(len(arr)),
        "min": round(float(np.min(arr)), 3),
        "p10": round(float(np.percentile(arr, 10)), 3),
        "median": round(float(np.median(arr)), 3),
        "mean": round(float(np.mean(arr)), 3),
        "p90": round(float(np.percentile(arr, 90)), 3),
        "max": round(float(np.max(arr)), 3),
        "modes": _find_modes(arr, bin_width=bin_width, min_separation=min_sep, top_k=top_k),
    }


def extract_ifc_stats(ifc_path):
    """Extracts raw metric architectural element dimensions from one ground-truth IFC file."""
    model = ifcopenshell.open(ifc_path)
    scale = float(ifcopenshell.util.unit.calculate_unit_scale(model))

    wall_thk_all, wall_thk_ext, wall_thk_int, wall_heights = [], [], [], []
    door_w, door_h = [], []
    win_w, win_h, win_sill = [], [], []
    col_dims, beam_w, beam_d, slab_thk, story_gaps = [], [], [], [], []

    # Storey elevations
    elevs = sorted(set(
        round(float(s.Elevation) * scale, 3)
        for s in model.by_type("IfcBuildingStorey")
        if s.Elevation is not None
    ))
    for i in range(len(elevs) - 1):
        dz = elevs[i + 1] - elevs[i]
        if 2.1 <= dz <= 6.5:
            story_gaps.append(dz)

    # Walls
    seen_walls = set()
    for w in model.by_type("IfcWall"):
        if w.id() in seen_walls:
            continue
        seen_walls.add(w.id())
        thk, h, is_ext = _extract_wall_thickness_and_height(w, scale)
        if thk is not None:
            wall_thk_all.append(thk)
            if is_ext is True:
                wall_thk_ext.append(thk)
            elif is_ext is False:
                wall_thk_int.append(thk)
        if h is not None:
            wall_heights.append(h)

    # Doors
    for d in model.by_type("IfcDoor"):
        ow = getattr(d, "OverallWidth", None)
        oh = getattr(d, "OverallHeight", None)
        if ow and 0.45 <= float(ow) * scale <= 3.2:
            door_w.append(float(ow) * scale)
        if oh and 1.70 <= float(oh) * scale <= 3.5:
            door_h.append(float(oh) * scale)

    # Windows
    for wi in model.by_type("IfcWindow"):
        ow = getattr(wi, "OverallWidth", None)
        oh = getattr(wi, "OverallHeight", None)
        if ow and 0.30 <= float(ow) * scale <= 5.0:
            win_w.append(float(ow) * scale)
        if oh and 0.30 <= float(oh) * scale <= 4.0:
            win_h.append(float(oh) * scale)
        try:
            mat = ifcopenshell.util.placement.get_local_placement(wi.ObjectPlacement)
            wz = float(mat[2, 3]) * scale
            storey = ifcopenshell.util.element.get_container(wi)
            if storey and storey.is_a("IfcBuildingStorey") and storey.Elevation is not None:
                sill = wz - float(storey.Elevation) * scale
                if 0.0 <= sill <= 2.2:
                    win_sill.append(sill)
        except Exception:
            pass

    # Columns
    for c in model.by_type("IfcColumn"):
        dims = _extract_profile_dims(c, scale)
        if dims is not None:
            a, b, _ = dims
            if 0.08 <= min(a, b) and max(a, b) <= 1.8:
                col_dims.append(min(a, b))
                col_dims.append(max(a, b))

    # Beams
    for b in model.by_type("IfcBeam"):
        dims = _extract_profile_dims(b, scale)
        if dims is not None:
            x, y, _ = dims
            w_m, d_m = min(x, y), max(x, y)
            if 0.05 <= w_m <= 1.0 and 0.08 <= d_m <= 1.5:
                beam_w.append(w_m)
                beam_d.append(d_m)

    # Slabs
    for s in model.by_type("IfcSlab"):
        dims = _extract_profile_dims(s, scale)
        if dims is not None:
            _, _, dz = dims
            if 0.04 <= dz <= 0.80:
                slab_thk.append(dz)

    # MEP Ducts & Pipes (for runs_engine priors)
    duct_dims, pipe_dims = [], []
    for cls_name, bucket in (("IfcDuctSegment", duct_dims), ("IfcFlowSegment", duct_dims), ("IfcPipeSegment", pipe_dims)):
        try:
            for seg in model.by_type(cls_name):
                dims = _extract_profile_dims(seg, scale)
                if dims is not None:
                    a, b, _ = dims
                    d_min, d_max = min(a, b), max(a, b)
                    if 0.015 <= d_min and d_max <= 1.50:
                        bucket.append(round(d_max, 3))
        except Exception:
            pass

    return {
        "file": os.path.basename(ifc_path),
        "path": os.path.abspath(ifc_path),
        "schema": model.schema,
        "unit_scale_to_m": round(scale, 6),
        "counts": {
            "walls": len(seen_walls),
            "doors": len(model.by_type("IfcDoor")),
            "windows": len(model.by_type("IfcWindow")),
            "columns": len(model.by_type("IfcColumn")),
            "beams": len(model.by_type("IfcBeam")),
            "slabs": len(model.by_type("IfcSlab")),
            "mep_segments": len(duct_dims) + len(pipe_dims),
        },
        "raw": {
            "wall_thickness_all": wall_thk_all,
            "wall_thickness_ext": wall_thk_ext,
            "wall_thickness_int": wall_thk_int,
            "wall_height": wall_heights,
            "door_width": door_w,
            "door_height": door_h,
            "window_width": win_w,
            "window_height": win_h,
            "window_sill": win_sill,
            "column_dim": col_dims,
            "beam_width": beam_w,
            "beam_depth": beam_d,
            "slab_thickness": slab_thk,
            "story_height": story_gaps,
            "mep_duct_dim": duct_dims,
            "mep_pipe_dim": pipe_dims,
        },
    }


def ingest_ifc_corpus(ifc_paths, out_json=DEFAULT_OUT, free_space=False):
    """Ingests multiple ground-truth IFC files and writes aggregated learned priors JSON."""
    from scripts.process_scan_bundle import _ensure_file_hydrated, free_cloud_cache

    per_project = []
    agg = {
        k: [] for k in (
            "wall_thickness_all", "wall_thickness_ext", "wall_thickness_int", "wall_height",
            "door_width", "door_height", "window_width", "window_height", "window_sill",
            "column_dim", "beam_width", "beam_depth", "slab_thickness", "story_height",
            "mep_duct_dim", "mep_pipe_dim",
        )
    }

    for p in ifc_paths:
        if not os.path.isfile(p):
            continue
        print(f"Ingesting IFC ground truth: {p}", flush=True)
        try:
            _ensure_file_hydrated(p)
            st = extract_ifc_stats(p)
        except Exception as exc:
            print(f"  [Warn] Skipped {os.path.basename(p)}: {exc}", flush=True)
            continue
        finally:
            if free_space:
                free_cloud_cache(p)
        for k, vals in st["raw"].items():
            agg[k].extend(vals)
        per_project.append({
            "file": st["file"],
            "schema": st["schema"],
            "unit_scale_to_m": st["unit_scale_to_m"],
            "counts": st["counts"],
            "wall_thickness_median_m": round(float(np.median(st["raw"]["wall_thickness_all"])), 3) if st["raw"]["wall_thickness_all"] else None,
            "door_width_median_m": round(float(np.median(st["raw"]["door_width"])), 3) if st["raw"]["door_width"] else None,
            "window_width_median_m": round(float(np.median(st["raw"]["window_width"])), 3) if st["raw"]["window_width"] else None,
        })

    corpus = {
        "generated_at": datetime.datetime.now().isoformat(),
        "models_ingested": len(per_project),
        "projects": per_project,
        "distributions": {
            "wall_thickness_all_m": _summarize(agg["wall_thickness_all"], bin_width=0.012, min_sep=0.025, top_k=10),
            "wall_thickness_exterior_m": _summarize(agg["wall_thickness_ext"], bin_width=0.015, min_sep=0.03, top_k=6),
            "wall_thickness_interior_m": _summarize(agg["wall_thickness_int"], bin_width=0.012, min_sep=0.025, top_k=6),
            "wall_height_m": _summarize(agg["wall_height"], bin_width=0.08, min_sep=0.20, top_k=6),
            "door_width_m": _summarize(agg["door_width"], bin_width=0.025, min_sep=0.05, top_k=8),
            "door_height_m": _summarize(agg["door_height"], bin_width=0.04, min_sep=0.08, top_k=5),
            "window_width_m": _summarize(agg["window_width"], bin_width=0.05, min_sep=0.10, top_k=8),
            "window_height_m": _summarize(agg["window_height"], bin_width=0.05, min_sep=0.10, top_k=6),
            "window_sill_m": _summarize(agg["window_sill"], bin_width=0.05, min_sep=0.10, top_k=5),
            "column_dim_m": _summarize(agg["column_dim"], bin_width=0.03, min_sep=0.06, top_k=6),
            "beam_width_m": _summarize(agg["beam_width"], bin_width=0.025, min_sep=0.05, top_k=6),
            "beam_depth_m": _summarize(agg["beam_depth"], bin_width=0.03, min_sep=0.06, top_k=6),
            "slab_thickness_m": _summarize(agg["slab_thickness"], bin_width=0.02, min_sep=0.04, top_k=5),
            "story_height_m": _summarize(agg["story_height"], bin_width=0.10, min_sep=0.25, top_k=6),
            "mep_duct_dim_m": _summarize(agg["mep_duct_dim"], bin_width=0.025, min_sep=0.05, top_k=8),
            "mep_pipe_dim_m": _summarize(agg["mep_pipe_dim"], bin_width=0.015, min_sep=0.03, top_k=6),
        },
    }

    os.makedirs(os.path.dirname(os.path.abspath(out_json)), exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(corpus, f, indent=2)
    print(f"\nSaved Learned Priors Corpus ({len(per_project)} models): {out_json}")
    return corpus


def discover_gt_ifcs_from_inventory(inv_path):
    """Finds non-generated ground-truth .ifc files from project_archive_inventory.json."""
    if not os.path.isfile(inv_path):
        return []
    with open(inv_path, "r", encoding="utf-8") as f:
        inv = json.load(f)
    paths = []
    for group in ("paired_scan_and_bim", "bim_models_only"):
        for entry in inv.get(group, []):
            for b in entry.get("bims", []):
                if b.get("ext") != ".ifc":
                    continue
                name = b.get("name", "")
                # Skip our own automated pipeline outputs
                if name.endswith("_BIM.ifc") or "Automated_BIM" in name:
                    continue
                paths.append(b["path"])
    return sorted(set(paths))


def main():
    parser = argparse.ArgumentParser(description="Ingest ground-truth IFC models to learn empirical architectural priors.")
    parser.add_argument("--ifcs", nargs="*", help="Explicit IFC file paths to ingest")
    parser.add_argument("--from-inventory", default=DEFAULT_INVENTORY, help="Project archive inventory JSON path")
    parser.add_argument("--out", default=DEFAULT_OUT, help="Output learned priors JSON path")
    parser.add_argument("--free-space", action="store_true", help="Safely dehydrate OneDrive/ACCDocs cloud files after ingestion")
    args = parser.parse_args()

    ifc_paths = args.ifcs if args.ifcs else discover_gt_ifcs_from_inventory(args.from_inventory)
    if not ifc_paths:
        print("No ground-truth IFC files found.")
        return
    corpus = ingest_ifc_corpus(ifc_paths, out_json=args.out, free_space=args.free_space)
    for k, v in corpus["distributions"].items():
        if v.get("count", 0) > 0:
            print(f"  {k:<28s}: n={v['count']:4d} | med={v['median']:.3f}m | p10..p90=[{v['p10']:.3f}, {v['p90']:.3f}] | modes={v['modes']}")


if __name__ == "__main__":
    main()
