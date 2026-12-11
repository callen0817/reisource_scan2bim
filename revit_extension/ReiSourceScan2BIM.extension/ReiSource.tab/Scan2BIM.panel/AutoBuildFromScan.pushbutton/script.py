# -*- coding: utf-8 -*-
"""
ReiSource Scan2BIM — Auto-Build from Scan (Revit 2024-2027 pyRevit Pushbutton)

1. Prompts the user to select a point cloud (.e57, .las, .laz, .ply, .rcs, .rcp)
   and optionally a NavVis .bundle archive for tri-modal panorama vision fusion.
2. Runs the external Python 3.11+ ReiSource Scan2BIM engine (`scripts/process_scan_bundle.py`)
   in a subprocess using the repository's `.venv`.
3. Executes the generated `build_<project>_revit.py` directly inside the active Revit document.
"""

import glob
import os
import subprocess
import tempfile

from pyrevit import forms, script

output = script.get_output()


def _find_repo_root():
    env_root = os.environ.get("REISOURCE_SCAN2BIM_ROOT")
    if env_root and os.path.isfile(os.path.join(env_root, "scripts", "process_scan_bundle.py")):
        return env_root
    cur = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        if os.path.isfile(os.path.join(cur, "scripts", "process_scan_bundle.py")):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    return None


def main():
    repo_root = _find_repo_root()
    if not repo_root:
        forms.alert(
            "Could not locate the ReiSource Scan2BIM repository.\n"
            "Set the REISOURCE_SCAN2BIM_ROOT environment variable to your repo folder.",
            title="ReiSource Scan2BIM",
        )
        return

    venv_py = os.path.join(repo_root, ".venv", "Scripts", "python.exe")
    if not os.path.isfile(venv_py):
        venv_py = "python"

    cloud_path = forms.pick_file(
        files_filter="Point Clouds (*.e57;*.las;*.laz;*.ply;*.npz)|*.e57;*.las;*.laz;*.ply;*.npz|All Files (*.*)|*.*",
        title="Select Point Cloud for Auto-Build",
    )
    if not cloud_path:
        return

    use_bundle = forms.alert(
        "Do you also have a NavVis .bundle archive for Panorama Vision + 24-bit Depth Fusion?",
        title="ReiSource Scan2BIM",
        yes=True,
        no=True,
    )
    bundle_path = None
    if use_bundle:
        bundle_path = forms.pick_file(
            files_filter="NavVis Bundles (*.bundle;*.zip)|*.bundle;*.zip|All Files (*.*)|*.*",
            title="Select NavVis .bundle Archive (Optional)",
        )

    out_dir = tempfile.mkdtemp(prefix="reisource_s2b_")
    cmd = [
        venv_py,
        os.path.join(repo_root, "scripts", "process_scan_bundle.py"),
        "--input",
        cloud_path,
        "--out",
        out_dir,
    ]
    if bundle_path:
        cmd.extend(["--bundle", bundle_path])

    output.print_md("## ReiSource Scan2BIM — Running Automated Extraction")
    output.print_md("- **Point Cloud:** `{}`".format(cloud_path))
    if bundle_path:
        output.print_md("- **NavVis Bundle:** `{}`".format(bundle_path))
    output.print_md("- **Output Folder:** `{}`".format(out_dir))

    proc = subprocess.Popen(
        cmd,
        cwd=repo_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        universal_newlines=True,
    )
    for line in iter(proc.stdout.readline, ""):
        if line:
            print(line.rstrip())
    proc.wait()

    if proc.returncode != 0:
        forms.alert(
            "Scan-to-BIM extraction exited with code {}. See the pyRevit output window for details.".format(
                proc.returncode
            ),
            title="ReiSource Scan2BIM Error",
        )
        return

    revit_scripts = glob.glob(os.path.join(out_dir, "build_*_revit.py"))
    if not revit_scripts:
        forms.alert(
            "Extraction completed, but no build_*_revit.py script was found in:\n{}".format(out_dir),
            title="ReiSource Scan2BIM",
        )
        return

    build_script = revit_scripts[0]
    output.print_md("### Building Native Revit Elements from `{}`...".format(os.path.basename(build_script)))
    with open(build_script, "r") as f:
        code = f.read()
    exec(compile(code, build_script, "exec"), {"__name__": "__main__", "__revit__": __revit__})
    output.print_md("**Done!** Native Revit model built successfully.")


if __name__ == "__main__":
    main()
