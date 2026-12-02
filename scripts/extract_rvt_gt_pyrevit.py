# -*- coding: utf-8 -*-
"""
reisource_scan2bim — pyRevit / Revit Python Ground-Truth Extractor
Run inside Autodesk Revit (pyRevit / Revit Python Shell / Dynamo) on any `.rvt` model
from `ACCDocs\\ReiSource\\*\\02_OUTPUT VDC` to export clean metric ground-truth JSON
(Levels, Walls, Doors, Windows, Columns, Beams, Ducts, Pipes, Plumbing Fixtures)
for `core/benchmark_engine.py` and `core/learned_architectural_priors.py`.
"""

import json
import os

FT_TO_M = 0.3048


def _xyz_to_m(pt):
    return [round(float(pt.X) * FT_TO_M, 4), round(float(pt.Y) * FT_TO_M, 4), round(float(pt.Z) * FT_TO_M, 4)]


def extract_revit_ground_truth(doc, out_json_path):
    """Extracts structured metric BIM ground truth from an active Autodesk Revit Document."""
    from Autodesk.Revit.DB import (
        BuiltInCategory,
        BuiltInParameter,
        FilteredElementCollector,
        LocationCurve,
        LocationPoint,
    )

    levels = []
    for lv in FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Levels).WhereElementIsNotElementType():
        levels.append({"name": lv.Name, "elevation": round(float(lv.Elevation) * FT_TO_M, 4)})
    levels.sort(key=lambda x: x["elevation"])

    walls = []
    for w in FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Walls).WhereElementIsNotElementType():
        loc = w.Location
        if not isinstance(loc, LocationCurve):
            continue
        c = loc.Curve
        p0 = _xyz_to_m(c.GetEndPoint(0))
        p1 = _xyz_to_m(c.GetEndPoint(1))
        h_param = w.get_Parameter(BuiltInParameter.WALL_USER_HEIGHT_PARAM)
        height_m = round(float(h_param.AsDouble()) * FT_TO_M, 4) if h_param else 3.0
        thk_m = round(float(w.Width) * FT_TO_M, 4) if hasattr(w, "Width") else 0.15
        wt = doc.GetElement(w.GetTypeId())
        wt_name = wt.Name if wt and hasattr(wt, "Name") else ""
        walls.append({
            "id": str(w.Id.IntegerValue),
            "name": wt_name,
            "start": p0[:2],
            "end": p1[:2],
            "base_z": p0[2],
            "length": round(float(c.Length) * FT_TO_M, 4),
            "thickness": thk_m,
            "height": height_m,
        })

    def _collect_family_instances(bic, cat_label):
        out = []
        for fi in FilteredElementCollector(doc).OfCategory(bic).WhereElementIsNotElementType():
            loc = fi.Location
            pos = None
            if isinstance(loc, LocationPoint):
                pos = _xyz_to_m(loc.Point)
            elif isinstance(loc, LocationCurve):
                pos = _xyz_to_m(loc.Curve.Evaluate(0.5, True))
            else:
                bb = fi.get_BoundingBox(None)
                if bb:
                    pos = [
                        round(0.5 * (bb.Min.X + bb.Max.X) * FT_TO_M, 4),
                        round(0.5 * (bb.Min.Y + bb.Max.Y) * FT_TO_M, 4),
                        round(float(bb.Min.Z) * FT_TO_M, 4),
                    ]
            if pos is None:
                continue
            sym = doc.GetElement(fi.GetTypeId())
            w_p = (sym.get_Parameter(BuiltInParameter.DOOR_WIDTH) or sym.get_Parameter(BuiltInParameter.WINDOW_WIDTH)) if sym else None
            h_p = (sym.get_Parameter(BuiltInParameter.DOOR_HEIGHT) or sym.get_Parameter(BuiltInParameter.WINDOW_HEIGHT)) if sym else None
            entry = {
                "id": str(fi.Id.IntegerValue),
                "category": cat_label,
                "name": sym.Name if sym and hasattr(sym, "Name") else fi.Name,
                "pos": pos,
            }
            if w_p and w_p.AsDouble() > 0:
                entry["width"] = round(float(w_p.AsDouble()) * FT_TO_M, 4)
            if h_p and h_p.AsDouble() > 0:
                entry["height"] = round(float(h_p.AsDouble()) * FT_TO_M, 4)
            out.append(entry)
        return out

    data = {
        "project": doc.Title,
        "levels": levels,
        "walls": walls,
        "doors": _collect_family_instances(BuiltInCategory.OST_Doors, "Doors"),
        "windows": _collect_family_instances(BuiltInCategory.OST_Windows, "Windows"),
        "columns": _collect_family_instances(BuiltInCategory.OST_StructuralColumns, "Columns"),
        "beams": _collect_family_instances(BuiltInCategory.OST_StructuralFraming, "Beams"),
        "plumbing": _collect_family_instances(BuiltInCategory.OST_PlumbingFixtures, "Plumbing Fixtures"),
        "ducts": _collect_family_instances(BuiltInCategory.OST_DuctCurves, "Ducts"),
        "pipes": _collect_family_instances(BuiltInCategory.OST_PipeCurves, "Pipes"),
    }

    os.makedirs(os.path.dirname(os.path.abspath(out_json_path)), exist_ok=True)
    with open(out_json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"Exported Revit GT ({len(walls)} walls, {len(data['doors'])} doors, {len(data['windows'])} windows): {out_json_path}")
    return data


if __name__ == "__main__":
    try:
        uiapp = __revit__  # noqa: F821
        doc = uiapp.ActiveUIDocument.Document
        slug = doc.Title.lower().replace(" ", "_")
        out_path = os.path.join(os.path.expanduser("~"), "Desktop", f"{slug}_rvt_gt.json")
        extract_revit_ground_truth(doc, out_path)
    except NameError:
        print("Run this script inside Autodesk Revit (pyRevit / Revit Python Shell / Dynamo).")
