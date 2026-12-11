# ReiSource Scan2BIM — Revit 2024–2027 pyRevit Extension

A 2-button Revit ribbon tab (**ReiSource → Scan2BIM**) for one-click automated Scan-to-BIM generation and continuous learning from finished Revit models.

## Buttons
1. **Auto-Build from Scan**: Pick any point cloud (`.e57`, `.las`, `.laz`, `.ply`, `.npz`) and optionally a NavVis `.bundle` archive. Runs the full Tri-Modal Scan-to-BIM engine and builds native Revit Walls, Floors, exact-dimension Doors/Windows (with mullion bay spacing), Columns, Beams, Casework, and Plumbing directly in the active document.
2. **Learn from Final RVT**: Extracts finished architectural dimensions from the active Revit model and merges them into `data/learned_priors_corpus.json` so future projects automatically improve.

## Installation in pyRevit
1. Open Revit 2024–2027 → **pyRevit** tab → **Settings** → **Custom Extension Directories**.
2. Add the path to this folder: `<repo_root>/revit_extension`.
3. Click **Save Settings and Reload**.
4. The **ReiSource** tab will appear in your Revit ribbon.
