# -*- coding: utf-8 -*-
"""
reisource_scan2bim — Native Autodesk Revit 2024–2027 Automation Generator
Generated: 2026-12-02T04:06:48.192595
Project: AV_ScanAR_Test Scan-to-BIM Model
"""

import json
import math
try:
    import clr
    clr.AddReference("RevitAPI")
    clr.AddReference("RevitServices")
    from Autodesk.Revit.DB import (
        Transaction, XYZ, Line, CurveLoop, Level, Wall, Floor,
        FilteredElementCollector, BuiltInCategory, BuiltInParameter, Structure,
        DirectShape, ElementId, GeometryCreationUtilities
    )
    IN_REVIT = True
except Exception:
    IN_REVIT = False

M_TO_FT = 3.280839895
MANIFEST_DATA = json.loads(r'''{
  "project": "AV_ScanAR_Test Scan-to-BIM Model",
  "target_lod": 300,
  "exact_as_built": true,
  "segmentation_backend": "geometric",
  "dominant_orientation_deg": 77.59,
  "bounds": {
    "x": [
      -13.504,
      6.326
    ],
    "y": [
      -3.215,
      7.895
    ],
    "z": [
      -0.613,
      3.107
    ]
  },
  "levels": [
    {
      "id": "Level_00",
      "name": "00_Ground_Floor",
      "elevation": -0.589
    },
    {
      "id": "Level_01",
      "name": "01_Ceiling_Level",
      "elevation": 2.249
    }
  ],
  "slabs": [
    {
      "id": "Floor_Level_00_01",
      "name": "Floor Slab 00_Ground_Floor (1)",
      "type": "InteriorFloor",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "x_min": -9.317,
      "x_max": 1.847,
      "y_min": -1.074,
      "y_max": 4.649,
      "polygon": [
        [
          1.088,
          -0.541
        ],
        [
          1.43,
          -0.616
        ],
        [
          1.771,
          -0.691
        ],
        [
          1.847,
          -0.349
        ],
        [
          1.505,
          -0.274
        ],
        [
          1.163,
          -0.199
        ],
        [
          1.348,
          2.269
        ],
        [
          -1.045,
          2.796
        ],
        [
          -1.537,
          2.187
        ],
        [
          -3.246,
          2.563
        ],
        [
          -3.629,
          4.081
        ],
        [
          -4.579,
          4.649
        ],
        [
          -5.256,
          1.572
        ],
        [
          -9.167,
          1.716
        ],
        [
          -9.242,
          1.374
        ],
        [
          -9.317,
          1.033
        ],
        [
          -4.874,
          0.055
        ],
        [
          -5.099,
          -0.971
        ],
        [
          -4.758,
          -1.046
        ],
        [
          -4.682,
          -0.704
        ],
        [
          -4.607,
          -0.362
        ],
        [
          -4.265,
          -0.438
        ],
        [
          -3.923,
          -0.513
        ],
        [
          -3.848,
          -0.171
        ],
        [
          0.254,
          -1.074
        ],
        [
          0.329,
          -0.732
        ],
        [
          0.404,
          -0.39
        ],
        [
          0.746,
          -0.466
        ]
      ],
      "elevation_top": -0.589,
      "thickness": 0.15
    }
  ],
  "ceilings": [
    {
      "id": "Ceiling_Level_00_01",
      "name": "Ceiling 00_Ground_Floor (1)",
      "type": "SuspendedCeiling",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "x_min": -4.206,
      "x_max": 1.906,
      "y_min": -1.211,
      "y_max": 3.411,
      "polygon": [
        [
          1.153,
          -1.211
        ],
        [
          1.906,
          2.207
        ],
        [
          -3.563,
          3.411
        ],
        [
          -3.639,
          3.069
        ],
        [
          -3.98,
          3.144
        ],
        [
          -4.206,
          2.119
        ],
        [
          -2.839,
          1.818
        ],
        [
          -3.215,
          0.109
        ]
      ],
      "elevation": 2.249,
      "thickness": 0.04
    }
  ],
  "walls": [
    {
      "id": "W_Level_00_01",
      "name": "Exterior Wall 01",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 6.263,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        -4.457,
        3.53
      ],
      "p2": [
        1.66,
        2.184
      ],
      "start": [
        -4.457,
        3.53
      ],
      "end": [
        1.66,
        2.184
      ],
      "base_elevation": -0.589,
      "openings": [
        {
          "id": "OP_W_Level_00_01_M1",
          "name": "Merged Door W_Level_00_01_1",
          "type": "Door",
          "offset": 1.65,
          "width": 1.172,
          "height": 2.134,
          "sill_z": -0.589
        }
      ],
      "mitred_polygon": [
        [
          -4.473070260238981,
          3.456022534257793
        ],
        [
          1.5692681083444755,
          2.126056705836822
        ],
        [
          1.7503889634637455,
          2.2418290507248155
        ],
        [
          -4.440396005123342,
          3.6044691342614246
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.599,
      "double_sided": false,
      "residuals": {
        "count": 4769,
        "mean_abs_error_m": 0.0182,
        "rmse_m": 0.0352,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_02",
      "name": "Exterior Wall 02",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 3.682,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        1.106,
        -1.224
      ],
      "p2": [
        -2.49,
        -0.433
      ],
      "start": [
        1.106,
        -1.224
      ],
      "end": [
        -2.49,
        -0.433
      ],
      "base_elevation": -0.589,
      "openings": [],
      "mitred_polygon": [
        [
          1.1220403920948918,
          -1.1500853750433286
        ],
        [
          -2.4735941351150315,
          -0.35865815581580285
        ],
        [
          -2.5062683902306695,
          -0.5071047558194344
        ],
        [
          1.0893661369792533,
          -1.2985319750469602
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.729,
      "double_sided": false,
      "residuals": {
        "count": 3760,
        "mean_abs_error_m": 0.0149,
        "rmse_m": 0.0356,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_03",
      "name": "Exterior Wall 03",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 6.159,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        -2.539,
        -0.242
      ],
      "p2": [
        -8.554,
        1.082
      ],
      "start": [
        -2.539,
        -0.242
      ],
      "end": [
        -8.554,
        1.082
      ],
      "base_elevation": -0.589,
      "openings": [
        {
          "id": "OP_W_Level_00_03_1",
          "name": "Detected Door W_Level_00_03_1",
          "type": "Door",
          "offset": 1.4,
          "width": 1.2,
          "height": 2.59,
          "sill_z": -0.589
        }
      ],
      "mitred_polygon": [
        [
          -2.5223351001229894,
          -0.16778572712950224
        ],
        [
          -8.537732029143564,
          1.1562500801967532
        ],
        [
          -8.570406284259201,
          1.0078034801931217
        ],
        [
          -2.5550093552386275,
          -0.31623232713313376
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.67,
      "double_sided": false,
      "residuals": {
        "count": 4149,
        "mean_abs_error_m": 0.0362,
        "rmse_m": 0.0522,
        "estimated_thickness_m": 0.1572
      }
    },
    {
      "id": "W_Level_00_04",
      "name": "Exterior Wall 04",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 2.654,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        1.66,
        2.184
      ],
      "p2": [
        1.089,
        -0.408
      ],
      "start": [
        1.66,
        2.184
      ],
      "end": [
        1.089,
        -0.408
      ],
      "base_elevation": -0.589,
      "openings": [
        {
          "id": "WIN_W_Level_00_04_1",
          "name": "Detected Window W_Level_00_04_1",
          "type": "Window",
          "offset": 1.256,
          "width": 1.1,
          "height": 1.776,
          "sill_z": 0.353
        }
      ],
      "mitred_polygon": [
        [
          1.5692681083444755,
          2.126056705836822
        ],
        [
          1.0150051467280647,
          -0.3920864582140618
        ],
        [
          1.1634517467316963,
          -0.42476071332970017
        ],
        [
          1.7503889634637455,
          2.2418290507248155
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.474,
      "double_sided": false,
      "residuals": {
        "count": 2561,
        "mean_abs_error_m": 0.0405,
        "rmse_m": 0.0586,
        "estimated_thickness_m": 0.2052
      }
    },
    {
      "id": "W_Level_00_05",
      "name": "Exterior Wall 05",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 3.272,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        -3.159,
        -0.105
      ],
      "p2": [
        -2.456,
        3.09
      ],
      "start": [
        -3.159,
        -0.105
      ],
      "end": [
        -2.456,
        3.09
      ],
      "base_elevation": -0.589,
      "openings": [],
      "mitred_polygon": [
        [
          -3.1011720344895686,
          -0.19601765925896703
        ],
        [
          -2.397867748149041,
          2.9992542667799142
        ],
        [
          -2.5136400930370337,
          3.1803751218991843
        ],
        [
          -3.216944379377562,
          -0.014896804139697198
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.353,
      "double_sided": false,
      "residuals": {
        "count": 4787,
        "mean_abs_error_m": 0.0754,
        "rmse_m": 0.0877,
        "estimated_thickness_m": 0.2352
      }
    },
    {
      "id": "W_Level_00_06",
      "name": "Interior Wall 06",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.224,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        -2.814,
        1.952
      ],
      "p2": [
        -2.271,
        3.049
      ],
      "start": [
        -2.814,
        1.952
      ],
      "end": [
        -2.271,
        3.049
      ],
      "base_elevation": -0.589,
      "openings": [],
      "mitred_polygon": [
        [
          -2.8283589242636773,
          1.7505356263279
        ],
        [
          -2.229682890345815,
          2.9622354670882034
        ],
        [
          -2.3132389571926972,
          3.1362652679996583
        ],
        [
          -2.692150635870898,
          2.3693609746843425
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.462,
      "double_sided": false,
      "residuals": {
        "count": 1558,
        "mean_abs_error_m": 0.0506,
        "rmse_m": 0.0663,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_08",
      "name": "Interior Wall 08",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.169,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        -2.948,
        1.035
      ],
      "p2": [
        -2.43,
        2.083
      ],
      "start": [
        -2.948,
        1.035
      ],
      "end": [
        -2.43,
        2.083
      ],
      "base_elevation": -0.589,
      "openings": [],
      "mitred_polygon": [
        [
          -3.084181066688547,
          0.5882772331613253
        ],
        [
          -2.8035032643175133,
          1.1563595166832918
        ],
        [
          -2.6672949759247335,
          1.7751848650397346
        ],
        [
          -2.9479727782957674,
          1.2071025815177685
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.615,
      "double_sided": false,
      "residuals": {
        "count": 2984,
        "mean_abs_error_m": 0.0485,
        "rmse_m": 0.0586,
        "estimated_thickness_m": 0.1284
      }
    },
    {
      "id": "W_Level_00_10",
      "name": "Interior Wall 10",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.834,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        -4.785,
        -0.602
      ],
      "p2": [
        -4.606,
        0.213
      ],
      "start": [
        -4.785,
        -0.602
      ],
      "end": [
        -4.606,
        0.213
      ],
      "base_elevation": -0.589,
      "openings": [],
      "mitred_polygon": [
        [
          -4.711152654604751,
          -0.6178840716449554
        ],
        [
          -4.515517882619245,
          0.270929357795228
        ],
        [
          -4.696638737738517,
          0.1551570129072352
        ],
        [
          -4.8595992546083835,
          -0.5852098165293169
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.846,
      "double_sided": false,
      "residuals": {
        "count": 1121,
        "mean_abs_error_m": 0.0042,
        "rmse_m": 0.0156,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_11",
      "name": "Interior Wall 11",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.861,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        -1.138,
        -0.082
      ],
      "p2": [
        -1.979,
        0.103
      ],
      "start": [
        -1.138,
        -0.082
      ],
      "end": [
        -1.979,
        0.103
      ],
      "base_elevation": -0.589,
      "openings": [],
      "mitred_polygon": [
        [
          -1.1220278740882323,
          -0.0073769679517891595
        ],
        [
          -1.9625053694549608,
          0.17761868773782225
        ],
        [
          -1.9951796245705993,
          0.02917208773419072
        ],
        [
          -1.1547021292038708,
          -0.15582356795542068
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.75,
      "double_sided": false,
      "residuals": {
        "count": 1273,
        "mean_abs_error_m": 0.0207,
        "rmse_m": 0.0392,
        "estimated_thickness_m": 0.2166
      }
    },
    {
      "id": "W_Level_00_12",
      "name": "Interior Wall 12",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.888,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        -2.697,
        1.992
      ],
      "p2": [
        -1.857,
        2.28
      ],
      "start": [
        -2.697,
        1.992
      ],
      "end": [
        -1.857,
        2.28
      ],
      "base_elevation": -0.589,
      "openings": [],
      "mitred_polygon": [
        [
          -2.6324394775237647,
          1.9335413512318056
        ],
        [
          -1.8324489522133882,
          2.2080267093899493
        ],
        [
          -1.881778876173472,
          2.351799302752149
        ],
        [
          -2.762531748236739,
          2.0496035143166482
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.308,
      "double_sided": false,
      "residuals": {
        "count": 1416,
        "mean_abs_error_m": 0.053,
        "rmse_m": 0.0659,
        "estimated_thickness_m": 0.2116
      }
    },
    {
      "id": "W_Level_00_13",
      "name": "Interior Wall 13",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.779,
      "base_z": -0.589,
      "height": 2.838,
      "p1": [
        1.533,
        1.607
      ],
      "p2": [
        2.293,
        1.439
      ],
      "start": [
        1.533,
        1.607
      ],
      "end": [
        2.293,
        1.439
      ],
      "base_elevation": -0.589,
      "openings": [],
      "mitred_polygon": [
        [
          1.590669788381033,
          1.5161883769741378
        ],
        [
          2.276750076966578,
          1.3651767513895403
        ],
        [
          2.309424332082216,
          1.5136233513931718
        ],
        [
          1.4748974434930402,
          1.6973092320934078
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.346,
      "double_sided": false,
      "residuals": {
        "count": 478,
        "mean_abs_error_m": 0.0354,
        "rmse_m": 0.0564,
        "estimated_thickness_m": 0.152
      }
    }
  ],
  "columns": [],
  "beams": [
    {
      "id": "BEAM_Level_00_01",
      "name": "Structural Beam 01",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "start": [
        -9.583,
        3.202,
        2.603
      ],
      "end": [
        -9.959,
        1.498,
        2.603
      ],
      "width": 0.144,
      "depth": 0.179,
      "length": 1.746,
      "top_z": 2.603,
      "bottom_z": 2.424,
      "justification": "top",
      "point_count": 219
    }
  ],
  "custom_elements": [
    {
      "id": "CUST_Level_00_01",
      "name": "AsBuilt Casework 01",
      "category": "Casework",
      "revit_category": "OST_Casework",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -0.412,
      "height": 1.087,
      "area_m2": 9.092,
      "polygon": [
        [
          -2.269,
          1.873
        ],
        [
          -1.192,
          -0.476
        ],
        [
          0.195,
          -0.782
        ],
        [
          0.401,
          -0.826
        ],
        [
          0.583,
          -0.858
        ],
        [
          0.755,
          -0.888
        ],
        [
          0.894,
          -0.863
        ],
        [
          0.91,
          -0.856
        ],
        [
          0.957,
          -0.756
        ],
        [
          1.012,
          -0.52
        ],
        [
          1.343,
          1.89
        ],
        [
          1.343,
          1.908
        ],
        [
          1.326,
          1.976
        ],
        [
          1.254,
          2.015
        ],
        [
          1.024,
          2.08
        ],
        [
          0.374,
          2.225
        ],
        [
          -0.974,
          2.521
        ],
        [
          -1.646,
          2.664
        ],
        [
          -1.766,
          2.69
        ],
        [
          -1.919,
          2.681
        ],
        [
          -1.934,
          2.678
        ]
      ],
      "point_count": 6313
    },
    {
      "id": "CUST_Level_00_02",
      "name": "AsBuilt Columns 02",
      "category": "Columns",
      "revit_category": "OST_Columns",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -0.418,
      "height": 2.143,
      "area_m2": 0.329,
      "polygon": [
        [
          -1.869,
          -0.317
        ],
        [
          -2.075,
          0.22
        ],
        [
          -2.284,
          0.253
        ],
        [
          -2.509,
          0.264
        ],
        [
          -2.875,
          0.087
        ],
        [
          -2.875,
          0.086
        ],
        [
          -2.875,
          0.083
        ],
        [
          -2.397,
          -0.196
        ],
        [
          -2.344,
          -0.223
        ],
        [
          -2.262,
          -0.241
        ],
        [
          -2.255,
          -0.243
        ],
        [
          -1.885,
          -0.318
        ]
      ],
      "point_count": 950
    },
    {
      "id": "CUST_Level_00_03",
      "name": "AsBuilt MechanicalEquipment 03",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.507,
      "height": 1.275,
      "area_m2": 0.374,
      "polygon": [
        [
          -5.391,
          -2.921
        ],
        [
          -5.377,
          -2.906
        ],
        [
          -6.169,
          -2.247
        ],
        [
          -6.175,
          -2.242
        ],
        [
          -6.745,
          -2.14
        ],
        [
          -6.812,
          -2.138
        ],
        [
          -6.813,
          -2.143
        ],
        [
          -6.234,
          -2.707
        ],
        [
          -6.225,
          -2.713
        ],
        [
          -6.18,
          -2.733
        ],
        [
          -6.132,
          -2.745
        ]
      ],
      "point_count": 917
    },
    {
      "id": "CUST_Level_00_04",
      "name": "AsBuilt Furniture 04",
      "category": "Furniture",
      "revit_category": "OST_Furniture",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -0.426,
      "height": 0.673,
      "area_m2": 0.566,
      "polygon": [
        [
          -2.156,
          1.636
        ],
        [
          -2.257,
          1.407
        ],
        [
          -2.302,
          1.151
        ],
        [
          -2.302,
          1.13
        ],
        [
          -2.256,
          1.028
        ],
        [
          -2.158,
          0.946
        ],
        [
          -1.893,
          0.892
        ],
        [
          -1.628,
          0.841
        ],
        [
          -1.517,
          0.895
        ],
        [
          -1.506,
          0.902
        ],
        [
          -1.483,
          0.926
        ],
        [
          -1.437,
          0.991
        ],
        [
          -1.392,
          1.242
        ],
        [
          -1.391,
          1.482
        ],
        [
          -1.391,
          1.488
        ],
        [
          -1.392,
          1.493
        ],
        [
          -1.424,
          1.501
        ]
      ],
      "point_count": 822
    },
    {
      "id": "CUST_Level_00_05",
      "name": "AsBuilt MechanicalEquipment 05",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.523,
      "height": 1.352,
      "area_m2": 0.253,
      "polygon": [
        [
          1.212,
          -0.975
        ],
        [
          1.291,
          -1.075
        ],
        [
          1.601,
          -0.612
        ],
        [
          1.705,
          -0.408
        ],
        [
          1.702,
          -0.397
        ],
        [
          1.473,
          0.022
        ],
        [
          1.469,
          0.024
        ],
        [
          1.431,
          0.028
        ],
        [
          1.429,
          0.027
        ],
        [
          1.427,
          0.024
        ],
        [
          1.4,
          -0.1
        ],
        [
          1.244,
          -0.8
        ]
      ],
      "point_count": 670
    },
    {
      "id": "CUST_Level_00_06",
      "name": "AsBuilt SanitaryTerminal 06",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -0.159,
      "height": 0.768,
      "area_m2": 0.195,
      "polygon": [
        [
          -4.233,
          4.221
        ],
        [
          -4.555,
          4.22
        ],
        [
          -4.682,
          4.116
        ],
        [
          -4.819,
          3.964
        ],
        [
          -4.821,
          3.961
        ],
        [
          -4.608,
          3.809
        ],
        [
          -4.559,
          3.78
        ],
        [
          -4.51,
          3.765
        ],
        [
          -4.329,
          3.78
        ],
        [
          -4.282,
          3.813
        ],
        [
          -4.249,
          4.019
        ],
        [
          -4.247,
          4.035
        ]
      ],
      "point_count": 225
    }
  ],
  "doors": [
    {
      "id": "OP_W_Level_00_01_M1",
      "name": "Merged Door W_Level_00_01_1",
      "host": "W_Level_00_01",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 1.65,
      "width": 1.172,
      "height": 2.134,
      "sill_z": -0.589,
      "pos": [
        -2.845,
        3.176,
        -0.589
      ]
    },
    {
      "id": "OP_W_Level_00_03_1",
      "name": "Detected Door W_Level_00_03_1",
      "host": "W_Level_00_03",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 1.4,
      "width": 1.2,
      "height": 2.59,
      "sill_z": -0.589,
      "pos": [
        -3.906,
        0.059,
        -0.589
      ]
    }
  ],
  "windows": [
    {
      "id": "WIN_W_Level_00_04_1",
      "name": "Detected Window W_Level_00_04_1",
      "host": "W_Level_00_04",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Window",
      "offset": 1.256,
      "width": 1.1,
      "height": 1.776,
      "sill_z": 0.353,
      "pos": [
        1.39,
        0.957,
        0.353
      ]
    }
  ],
  "spaces": [],
  "qa_metrics": {
    "00_Ground_Floor": {
      "floor_z": -0.589,
      "ceiling_z": 2.249,
      "walls": 11,
      "columns": 0,
      "beams": 1,
      "doors": 2,
      "windows": 1,
      "wall_cloud_recall_10cm": 0.6822,
      "mean_surface_support": 0.559
    }
  },
  "plumbing_fixtures": [],
  "casework": [],
  "source_point_cloud": "C:\\Users\\ChristopherAllen\\OneDrive - Reisource\\_INTERNAL\\AV scanAR_Data Sync\\test.e57",
  "navvis_bundle": {
    "bundle_path": "C:\\Users\\ChristopherAllen\\OneDrive - Reisource\\_INTERNAL\\AV scanAR_Data Sync",
    "datasets_count": 1,
    "total_panoramas": 8,
    "index_json": "C:\\Users\\ChristopherAllen\\OneDrive - Reisource\\Desktop\\AIs2b\\data\\av_scanar_test_navvis_index.json"
  }
}''')

def m2ft(val):
    return float(val) * M_TO_FT

def get_or_create_exact_wall_type(doc, target_thickness_m, wall_type_hint="Interior", _cache=None):
    thk_mm = int(round(float(target_thickness_m) * 1000.0))
    type_name = f"AsBuilt_Wall_{thk_mm}mm"
    if _cache is not None and type_name in _cache:
        return _cache[type_name]
    for wt in FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Walls).WhereElementIsElementType():
        if hasattr(wt, "Name") and wt.Name == type_name:
            if _cache is not None:
                _cache[type_name] = wt
            return wt
    target_ft = m2ft(target_thickness_m)
    best, best_diff = None, float("inf")
    for wt in FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Walls).WhereElementIsElementType():
        try:
            diff = abs(float(wt.Width) - target_ft)
            if diff < best_diff:
                best_diff, best = diff, wt
        except Exception:
            continue
    if best is None:
        return None
    try:
        new_wt = best.Duplicate(type_name)
        cs = new_wt.GetCompoundStructure()
        if cs is not None:
            layers = list(cs.GetLayers())
            if layers:
                other_ft = sum(float(l.Width) for l in layers[1:])
                cs.SetLayerWidth(0, max(m2ft(0.01), target_ft - other_ft))
                new_wt.SetCompoundStructure(cs)
        if _cache is not None:
            _cache[type_name] = new_wt
        return new_wt
    except Exception:
        return best

def build_model(doc):
    t = Transaction(doc, "reisource_scan2bim — Build Model")
    t.Start()

    existing_lvls = {l.Name: l for l in FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Levels).WhereElementIsNotElementType()}
    level_map = {}
    base_level = None
    for lvl_info in MANIFEST_DATA.get("levels", []):
        lvl = existing_lvls.get(lvl_info["name"])
        if not lvl:
            lvl = Level.Create(doc, m2ft(lvl_info["elevation"]))
            lvl.Name = lvl_info["name"]
        level_map[lvl_info.get("id", lvl_info["name"])] = lvl
        level_map[lvl_info["name"]] = lvl
        if base_level is None:
            base_level = lvl
    if not base_level:
        base_level = Level.Create(doc, 0.0)
        base_level.Name = "01_Ground Floor"

    def _get_lvl(item):
        return level_map.get(item.get("level_id") or item.get("level_name"), base_level)

    floor_type = FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Floors).WhereElementIsElementType().FirstElement()
    if floor_type is not None:
        for s in MANIFEST_DATA.get("slabs", MANIFEST_DATA.get("floors", [])):
            lvl = _get_lvl(s)
            elev = m2ft(s.get("elevation_top", s.get("elevation", 0.0)))
            poly = s.get("polygon") or [
                [s["x_min"], s["y_min"]], [s["x_max"], s["y_min"]],
                [s["x_max"], s["y_max"]], [s["x_min"], s["y_max"]]
            ]
            loop = CurveLoop()
            for i in range(len(poly)):
                pa, pb = poly[i], poly[(i + 1) % len(poly)]
                loop.Append(Line.CreateBound(XYZ(m2ft(pa[0]), m2ft(pa[1]), elev), XYZ(m2ft(pb[0]), m2ft(pb[1]), elev)))
            Floor.Create(doc, [loop], floor_type.Id, lvl.Id)

    created_walls = {}
    wall_levels = {}
    wall_type_cache = {}
    for w in MANIFEST_DATA.get("walls", []):
        p1 = w.get("start", w.get("p1"))
        p2 = w.get("end", w.get("p2"))
        z_ft = m2ft(w.get("base_elevation", w.get("base_z", 0.0)))
        pa, pb = XYZ(m2ft(p1[0]), m2ft(p1[1]), z_ft), XYZ(m2ft(p2[0]), m2ft(p2[1]), z_ft)
        if pa.DistanceTo(pb) < 0.1:
            continue
        lvl = _get_lvl(w)
        wt = get_or_create_exact_wall_type(doc, w.get("thickness", 0.127), w.get("type", "Interior"), _cache=wall_type_cache)
        if wt is not None:
            created_walls[w["id"]] = Wall.Create(doc, Line.CreateBound(pa, pb), wt.Id, lvl.Id, m2ft(w["height"]), 0.0, False, False)
            wall_levels[w["id"]] = lvl

    door_sym = FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Doors).WhereElementIsElementType().FirstElement()
    if door_sym is not None:
        if not door_sym.IsActive:
            door_sym.Activate()
            doc.Regenerate()
        for d in MANIFEST_DATA.get("doors", MANIFEST_DATA.get("openings", [])):
            host_id = d.get("host", d.get("host_wall"))
            host = created_walls.get(host_id)
            pos = d.get("pos", d.get("location"))
            if host and pos:
                lvl = wall_levels.get(host_id, base_level)
                doc.Create.NewFamilyInstance(XYZ(m2ft(pos[0]), m2ft(pos[1]), m2ft(pos[2])), door_sym, host, lvl, Structure.StructuralType.NonStructural)

    col_sym = FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_StructuralColumns).WhereElementIsElementType().FirstElement()
    if col_sym is not None:
        if not col_sym.IsActive:
            col_sym.Activate()
            doc.Regenerate()
        for c in MANIFEST_DATA.get("columns", []):
            lvl = _get_lvl(c)
            cx, cy = c["center"]
            pt = XYZ(m2ft(cx), m2ft(cy), m2ft(c.get("base_z", 0.0)))
            doc.Create.NewFamilyInstance(pt, col_sym, lvl, Structure.StructuralType.Column)

    beam_sym = FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_StructuralFraming).WhereElementIsElementType().FirstElement()
    if beam_sym is not None:
        if not beam_sym.IsActive:
            beam_sym.Activate()
            doc.Regenerate()
        for b in MANIFEST_DATA.get("beams", []):
            lvl = _get_lvl(b)
            s, e = b["start"], b["end"]
            pa = XYZ(m2ft(s[0]), m2ft(s[1]), m2ft(b.get("top_z", s[2])))
            pb = XYZ(m2ft(e[0]), m2ft(e[1]), m2ft(b.get("top_z", e[2])))
            if pa.DistanceTo(pb) >= 0.2:
                doc.Create.NewFamilyInstance(Line.CreateBound(pa, pb), beam_sym, lvl, Structure.StructuralType.Beam)

    cat_map = {
        "OST_Casework": BuiltInCategory.OST_Casework,
        "OST_Columns": BuiltInCategory.OST_Columns,
        "OST_Furniture": BuiltInCategory.OST_Furniture,
        "OST_PlumbingFixtures": BuiltInCategory.OST_PlumbingFixtures,
        "OST_MechanicalEquipment": BuiltInCategory.OST_MechanicalEquipment,
        "OST_SpecialityEquipment": BuiltInCategory.OST_SpecialityEquipment,
    }
    for cust in MANIFEST_DATA.get("custom_elements", []):
        poly = cust.get("polygon") or []
        if len(poly) < 3:
            continue
        try:
            z_ft = m2ft(cust.get("base_z", 0.0))
            h_ft = max(m2ft(0.05), m2ft(cust.get("height", 0.5)))
            loop = CurveLoop()
            for i in range(len(poly)):
                pa, pb = poly[i], poly[(i + 1) % len(poly)]
                loop.Append(Line.CreateBound(XYZ(m2ft(pa[0]), m2ft(pa[1]), z_ft), XYZ(m2ft(pb[0]), m2ft(pb[1]), z_ft)))
            solid = GeometryCreationUtilities.CreateExtrusionGeometry([loop], XYZ.BasisZ, h_ft)
            bic = cat_map.get(cust.get("revit_category", ""), BuiltInCategory.OST_SpecialityEquipment)
            ds = DirectShape.CreateElement(doc, ElementId(bic))
            ds.SetShape([solid])
            ds.Name = cust.get("name", cust.get("id", "AsBuilt_Element"))
        except Exception:
            pass

    print("Revit elements instantiated successfully.")
    t.Commit()

if __name__ == "__main__":
    if IN_REVIT:
        uiapp = __revit__  # noqa: F821
        build_model(uiapp.ActiveUIDocument.Document)
    else:
        print(f"Loaded manifest: {MANIFEST_DATA.get('project')} ({len(MANIFEST_DATA.get('walls', []))} walls)")
