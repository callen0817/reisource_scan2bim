# -*- coding: utf-8 -*-
"""
reisource_scan2bim — Native Autodesk Revit 2024–2027 Automation Generator
Generated: 2026-12-02T04:07:11.025270
Project: 245_E_25_15F Scan-to-BIM Model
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
  "project": "245_E_25_15F Scan-to-BIM Model",
  "target_lod": 300,
  "exact_as_built": true,
  "segmentation_backend": "geometric",
  "dominant_orientation_deg": 60.81,
  "bounds": {
    "x": [
      -22.682,
      -1.417
    ],
    "y": [
      0.673,
      28.336
    ],
    "z": [
      -8.781,
      -5.375
    ]
  },
  "levels": [
    {
      "id": "Level_00",
      "name": "00_Ground_Floor",
      "elevation": -8.608
    },
    {
      "id": "Level_01",
      "name": "01_Ceiling_Level",
      "elevation": -6.134
    }
  ],
  "slabs": [
    {
      "id": "Floor_Level_00_01",
      "name": "Floor Slab 00_Ground_Floor (1)",
      "type": "InteriorFloor",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "x_min": -13.966,
      "x_max": -1.277,
      "y_min": 0.679,
      "y_max": 14.149,
      "polygon": [
        [
          -5.581,
          0.679
        ],
        [
          -1.277,
          9.099
        ],
        [
          -5.861,
          11.66
        ],
        [
          -5.142,
          13.664
        ],
        [
          -5.448,
          13.834
        ],
        [
          -5.753,
          14.005
        ],
        [
          -5.924,
          13.7
        ],
        [
          -6.095,
          13.394
        ],
        [
          -6.4,
          13.565
        ],
        [
          -6.706,
          13.735
        ],
        [
          -6.876,
          13.43
        ],
        [
          -7.047,
          13.124
        ],
        [
          -8.88,
          14.149
        ],
        [
          -10.004,
          13.573
        ],
        [
          -10.552,
          11.875
        ],
        [
          -10.246,
          11.704
        ],
        [
          -13.966,
          5.764
        ]
      ],
      "elevation_top": -8.608,
      "thickness": 0.15
    },
    {
      "id": "Floor_Level_00_02",
      "name": "Floor Slab 00_Ground_Floor (2)",
      "type": "InteriorFloor",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "x_min": -21.111,
      "x_max": -7.767,
      "y_min": 11.443,
      "y_max": 27.277,
      "polygon": [
        [
          -14.326,
          11.578
        ],
        [
          -11.253,
          17.078
        ],
        [
          -11.559,
          17.248
        ],
        [
          -11.046,
          18.165
        ],
        [
          -11.352,
          18.336
        ],
        [
          -11.658,
          18.507
        ],
        [
          -11.487,
          18.812
        ],
        [
          -11.316,
          19.118
        ],
        [
          -11.622,
          19.288
        ],
        [
          -10.562,
          21.903
        ],
        [
          -10.867,
          22.074
        ],
        [
          -11.173,
          22.245
        ],
        [
          -9.466,
          25.3
        ],
        [
          -7.938,
          24.447
        ],
        [
          -7.767,
          24.752
        ],
        [
          -11.569,
          27.277
        ],
        [
          -11.739,
          26.972
        ],
        [
          -12.045,
          27.142
        ],
        [
          -14.093,
          23.476
        ],
        [
          -16.843,
          25.012
        ],
        [
          -21.111,
          17.373
        ],
        [
          -18.226,
          15.361
        ],
        [
          -18.738,
          14.444
        ],
        [
          -17.381,
          13.285
        ],
        [
          -17.552,
          12.979
        ],
        [
          -14.802,
          11.443
        ],
        [
          -14.631,
          11.749
        ]
      ],
      "elevation_top": -8.608,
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
      "x_min": -13.786,
      "x_max": -2.158,
      "y_min": 0.697,
      "y_max": 14.023,
      "polygon": [
        [
          -5.401,
          0.697
        ],
        [
          -2.158,
          6.502
        ],
        [
          -2.463,
          6.673
        ],
        [
          -2.769,
          6.844
        ],
        [
          -2.733,
          7.625
        ],
        [
          -3.65,
          8.137
        ],
        [
          -2.931,
          10.141
        ],
        [
          -5.681,
          11.678
        ],
        [
          -4.962,
          13.682
        ],
        [
          -5.268,
          13.852
        ],
        [
          -5.574,
          14.023
        ],
        [
          -6.086,
          13.107
        ],
        [
          -6.391,
          13.277
        ],
        [
          -6.697,
          13.448
        ],
        [
          -6.867,
          13.142
        ],
        [
          -7.038,
          12.837
        ],
        [
          -8.566,
          13.69
        ],
        [
          -10.102,
          10.94
        ],
        [
          -10.408,
          11.111
        ],
        [
          -10.713,
          11.282
        ],
        [
          -13.786,
          5.782
        ]
      ],
      "elevation": -6.134,
      "thickness": 0.04
    }
  ],
  "walls": [
    {
      "id": "W_Level_00_01",
      "name": "Exterior Wall 01",
      "type": "Exterior",
      "thickness": 0.271,
      "length": 11.018,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -8.797,
        14.922
      ],
      "p2": [
        -14.171,
        5.304
      ],
      "start": [
        -8.797,
        14.922
      ],
      "end": [
        -14.171,
        5.304
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -8.95266533790417,
          14.9221107354225
        ],
        [
          -14.289370854012292,
          5.369764467907246
        ],
        [
          -14.052788719135298,
          5.237590743373796
        ],
        [
          -8.641948863067457,
          14.922632525654006
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.629,
      "double_sided": true,
      "residuals": {
        "count": 20534,
        "mean_abs_error_m": 0.0334,
        "rmse_m": 0.0531,
        "estimated_thickness_m": 0.2693
      }
    },
    {
      "id": "W_Level_00_02",
      "name": "Interior Wall 02",
      "type": "Interior",
      "thickness": 0.104,
      "length": 9.044,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -3.856,
        10.587
      ],
      "p2": [
        -8.267,
        2.691
      ],
      "start": [
        -3.856,
        10.587
      ],
      "end": [
        -8.267,
        2.691
      ],
      "base_elevation": -8.608,
      "openings": [
        {
          "id": "OP_W_Level_00_02_M1",
          "name": "Merged Door W_Level_00_02_1",
          "type": "Door",
          "offset": 2.903,
          "width": 0.945,
          "height": 2.134,
          "sill_z": -8.608
        }
      ],
      "mitred_polygon": [
        [
          -3.8643282082736845,
          10.67871798408343
        ],
        [
          -8.275520256141313,
          2.7829789805810297
        ],
        [
          -8.258862928103959,
          2.5995599700541607
        ],
        [
          -3.8476708802363295,
          10.495298973556562
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.679,
      "double_sided": true,
      "residuals": {
        "count": 17982,
        "mean_abs_error_m": 0.0308,
        "rmse_m": 0.043,
        "estimated_thickness_m": 0.0993
      }
    },
    {
      "id": "W_Level_00_03",
      "name": "Exterior Wall 03",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 6.869,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -2.181,
        6.586
      ],
      "p2": [
        -5.531,
        0.589
      ],
      "start": [
        -2.181,
        6.586
      ],
      "end": [
        -5.531,
        0.589
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -2.284512484193058,
          6.556663245522401
        ],
        [
          -5.560622943911607,
          0.6926444370268148
        ],
        [
          -5.502061769106371,
          0.4858145823021387
        ],
        [
          -2.0776826294683812,
          6.615224420327635
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.759,
      "double_sided": false,
      "residuals": {
        "count": 8382,
        "mean_abs_error_m": 0.0366,
        "rmse_m": 0.049,
        "estimated_thickness_m": 0.0946
      }
    },
    {
      "id": "W_Level_00_04",
      "name": "Exterior Wall 04",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 5.239,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -5.868,
        11.711
      ],
      "p2": [
        -1.294,
        9.156
      ],
      "start": [
        -5.868,
        11.711
      ],
      "end": [
        -1.294,
        9.156
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -5.971346721491744,
          11.681754348922823
        ],
        [
          -1.397522661027878,
          9.126449986036192
        ],
        [
          -1.1906928063032025,
          9.185011160841427
        ],
        [
          -5.764516866767068,
          11.740315523728057
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.792,
      "double_sided": false,
      "residuals": {
        "count": 6070,
        "mean_abs_error_m": 0.0165,
        "rmse_m": 0.0352,
        "estimated_thickness_m": 0.0893
      }
    },
    {
      "id": "W_Level_00_05",
      "name": "Exterior Wall 05",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 5.212,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -8.085,
        2.016
      ],
      "p2": [
        -5.543,
        6.566
      ],
      "start": [
        -8.085,
        2.016
      ],
      "end": [
        -5.543,
        6.566
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -7.981113821241522,
          2.0449244586027078
        ],
        [
          -5.47625214378554,
          6.52845948279831
        ],
        [
          -5.608947658550496,
          6.602593822758031
        ],
        [
          -8.187943675966196,
          1.986363283797473
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.326,
      "double_sided": false,
      "residuals": {
        "count": 3955,
        "mean_abs_error_m": 0.0459,
        "rmse_m": 0.0586,
        "estimated_thickness_m": 0.2147
      }
    },
    {
      "id": "W_Level_00_06",
      "name": "Interior Wall 06",
      "type": "Interior",
      "thickness": 0.111,
      "length": 4.767,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -2.704,
        9.943
      ],
      "p2": [
        -5.029,
        5.782
      ],
      "start": [
        -2.704,
        9.943
      ],
      "end": [
        -5.029,
        5.782
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -2.789143967655203,
          9.903921080092696
        ],
        [
          -5.077034873000693,
          5.808749239676625
        ],
        [
          -4.980132227349969,
          5.754611662469197
        ],
        [
          -2.6181069820447584,
          9.982479017650222
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.645,
      "double_sided": true,
      "residuals": {
        "count": 9843,
        "mean_abs_error_m": 0.0323,
        "rmse_m": 0.0484,
        "estimated_thickness_m": 0.1148
      }
    },
    {
      "id": "W_Level_00_07",
      "name": "Exterior Wall 07",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 3.43,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -9.479,
        2.617
      ],
      "p2": [
        -12.474,
        4.29
      ],
      "start": [
        -9.479,
        2.617
      ],
      "end": [
        -12.474,
        4.29
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -9.508192591211918,
          2.719997454362295
        ],
        [
          -12.436589258201012,
          4.356034319903862
        ],
        [
          -12.510723598160732,
          4.223338805138906
        ],
        [
          -9.449631416406683,
          2.5131675996376193
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.417,
      "double_sided": false,
      "residuals": {
        "count": 3439,
        "mean_abs_error_m": 0.0356,
        "rmse_m": 0.0508,
        "estimated_thickness_m": 0.1264
      }
    },
    {
      "id": "W_Level_00_08",
      "name": "Exterior Wall 08",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 3.137,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -11.536,
        16.452
      ],
      "p2": [
        -8.797,
        14.922
      ],
      "start": [
        -11.536,
        16.452
      ],
      "end": [
        -8.797,
        14.922
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -11.57313760061383,
          16.386116372107683
        ],
        [
          -8.95266533790417,
          14.9221107354225
        ],
        [
          -8.641948863067457,
          14.922632525654006
        ],
        [
          -11.49900326065411,
          16.518811886872637
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.756,
      "double_sided": false,
      "residuals": {
        "count": 4162,
        "mean_abs_error_m": 0.0179,
        "rmse_m": 0.0316,
        "estimated_thickness_m": 0.1917
      }
    },
    {
      "id": "W_Level_00_09",
      "name": "Exterior Wall 09",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 3.169,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -9.81,
        7.876
      ],
      "p2": [
        -8.265,
        10.642
      ],
      "start": [
        -9.81,
        7.876
      ],
      "end": [
        -8.265,
        10.642
      ],
      "base_elevation": -8.608,
      "openings": [
        {
          "id": "OP_W_Level_00_09_1",
          "name": "Detected Door W_Level_00_09_1",
          "type": "Door",
          "offset": 1.95,
          "width": 0.7,
          "height": 2.044,
          "sill_z": -8.608
        }
      ],
      "mitred_polygon": [
        [
          -9.780881784025519,
          7.772415880847965
        ],
        [
          -8.17271563530418,
          10.650925827090129
        ],
        [
          -8.356622371751836,
          10.63339550224511
        ],
        [
          -9.839442958830753,
          7.979245735572641
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.655,
      "double_sided": false,
      "residuals": {
        "count": 6179,
        "mean_abs_error_m": 0.0388,
        "rmse_m": 0.0523,
        "estimated_thickness_m": 0.168
      }
    },
    {
      "id": "W_Level_00_10",
      "name": "Exterior Wall 10",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 3.02,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -10.813,
        11.314
      ],
      "p2": [
        -8.177,
        9.841
      ],
      "start": [
        -10.813,
        11.314
      ],
      "end": [
        -8.177,
        9.841
      ],
      "base_elevation": -8.608,
      "openings": [
        {
          "id": "WIN_W_Level_00_10_1",
          "name": "Detected Window W_Level_00_10_1",
          "type": "Window",
          "offset": 1.7,
          "width": 1.2,
          "height": 1.445,
          "sill_z": -7.699
        }
      ],
      "mitred_polygon": [
        [
          -10.73210085108946,
          11.18140013404886
        ],
        [
          -8.214151329512616,
          9.77467190992887
        ],
        [
          -8.140016989552896,
          9.907367424693824
        ],
        [
          -10.894548646006733,
          11.446269373347262
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.346,
      "double_sided": false,
      "residuals": {
        "count": 3675,
        "mean_abs_error_m": 0.0484,
        "rmse_m": 0.0602,
        "estimated_thickness_m": 0.1915
      }
    },
    {
      "id": "W_Level_00_11",
      "name": "Exterior Wall 11",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 4.311,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -11.428,
        8.779
      ],
      "p2": [
        -9.325,
        12.543
      ],
      "start": [
        -11.428,
        8.779
      ],
      "end": [
        -9.325,
        12.543
      ],
      "base_elevation": -8.608,
      "openings": [
        {
          "id": "WIN_W_Level_00_11_1",
          "name": "Detected Window W_Level_00_11_1",
          "type": "Window",
          "offset": 1.15,
          "width": 1.9,
          "height": 1.317,
          "sill_z": -7.678
        },
        {
          "id": "OP_W_Level_00_11_C2",
          "name": "Corner Door W_Level_00_11_2",
          "type": "Door",
          "offset": 3.74,
          "width": 1.083,
          "height": 2.032,
          "sill_z": -8.608
        }
      ],
      "mitred_polygon": [
        [
          -11.324174286496232,
          8.808735543038756
        ],
        [
          -9.295515510908187,
          12.439899193451785
        ],
        [
          -9.354076685713421,
          12.646729048176459
        ],
        [
          -11.531004141220906,
          8.750174368233521
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.353,
      "double_sided": false,
      "residuals": {
        "count": 5009,
        "mean_abs_error_m": 0.0534,
        "rmse_m": 0.0681,
        "estimated_thickness_m": 0.207
      }
    },
    {
      "id": "W_Level_00_12",
      "name": "Exterior Wall 12",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 2.925,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -5.531,
        0.589
      ],
      "p2": [
        -8.085,
        2.016
      ],
      "start": [
        -5.531,
        0.589
      ],
      "end": [
        -8.085,
        2.016
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -5.560622943911606,
          0.6926444370268144
        ],
        [
          -7.981113821241521,
          2.044924458602708
        ],
        [
          -8.187943675966196,
          1.986363283797473
        ],
        [
          -5.502061769106371,
          0.4858145823021386
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.396,
      "double_sided": false,
      "residuals": {
        "count": 3475,
        "mean_abs_error_m": 0.0297,
        "rmse_m": 0.0452,
        "estimated_thickness_m": 0.1536
      }
    },
    {
      "id": "W_Level_00_13",
      "name": "Interior Wall 13",
      "type": "Interior",
      "thickness": 0.105,
      "length": 2.553,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -8.265,
        10.642
      ],
      "p2": [
        -10.493,
        11.887
      ],
      "start": [
        -8.265,
        10.642
      ],
      "end": [
        -10.493,
        11.887
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -8.17271563530418,
          10.650925827090129
        ],
        [
          -10.585732232788768,
          11.99903011745168
        ],
        [
          -10.400361319594477,
          11.77519172811349
        ],
        [
          -8.356622371751836,
          10.63339550224511
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.675,
      "double_sided": true,
      "residuals": {
        "count": 4790,
        "mean_abs_error_m": 0.0311,
        "rmse_m": 0.0523,
        "estimated_thickness_m": 0.1207
      }
    },
    {
      "id": "W_Level_00_14",
      "name": "Exterior Wall 14",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 2.596,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -9.936,
        12.885
      ],
      "p2": [
        -7.67,
        11.619
      ],
      "start": [
        -9.936,
        12.885
      ],
      "end": [
        -7.67,
        11.619
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -9.85452313108535,
          12.75220561185405
        ],
        [
          -7.706927273068787,
          11.552386599762354
        ],
        [
          -7.632792933109066,
          11.685082114527308
        ],
        [
          -10.016970926002623,
          13.017074851152453
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.682,
      "double_sided": false,
      "residuals": {
        "count": 5332,
        "mean_abs_error_m": 0.0386,
        "rmse_m": 0.0507,
        "estimated_thickness_m": 0.1661
      }
    },
    {
      "id": "W_Level_00_15",
      "name": "Exterior Wall 15",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 2.554,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -9.269,
        14.078
      ],
      "p2": [
        -7.04,
        12.832
      ],
      "start": [
        -9.269,
        14.078
      ],
      "end": [
        -7.04,
        12.832
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -9.18806959046546,
          13.945112916182014
        ],
        [
          -7.010686208771845,
          12.728652208169063
        ],
        [
          -7.069247383577081,
          12.935482062893737
        ],
        [
          -9.350517385382734,
          14.209982155480416
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.795,
      "double_sided": false,
      "residuals": {
        "count": 3188,
        "mean_abs_error_m": 0.0292,
        "rmse_m": 0.0453,
        "estimated_thickness_m": 0.0963
      }
    },
    {
      "id": "W_Level_00_17",
      "name": "Exterior Wall 17",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 2.553,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -9.81,
        7.876
      ],
      "p2": [
        -12.039,
        9.121
      ],
      "start": [
        -9.81,
        7.876
      ],
      "end": [
        -12.039,
        9.121
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -9.839442958830753,
          7.979245735572641
        ],
        [
          -11.883181906673393,
          9.121041961441021
        ],
        [
          -12.193898381510106,
          9.120520171209515
        ],
        [
          -9.780881784025519,
          7.772415880847965
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.318,
      "double_sided": false,
      "residuals": {
        "count": 4601,
        "mean_abs_error_m": 0.0531,
        "rmse_m": 0.0636,
        "estimated_thickness_m": 0.1684
      }
    },
    {
      "id": "W_Level_00_18",
      "name": "Interior Wall 18",
      "type": "Interior",
      "thickness": 0.152,
      "length": 2.283,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -1.294,
        9.156
      ],
      "p2": [
        -2.408,
        7.162
      ],
      "start": [
        -1.294,
        9.156
      ],
      "end": [
        -2.408,
        7.162
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -1.3975226610278777,
          9.126449986036192
        ],
        [
          -2.4370595158481727,
          7.265748479251755
        ],
        [
          -2.3784983410429383,
          7.058918624527079
        ],
        [
          -1.1906928063032027,
          9.185011160841427
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.676,
      "double_sided": false,
      "residuals": {
        "count": 2635,
        "mean_abs_error_m": 0.0281,
        "rmse_m": 0.0483,
        "estimated_thickness_m": 0.1064
      }
    },
    {
      "id": "W_Level_00_19",
      "name": "Interior Wall 19",
      "type": "Interior",
      "thickness": 0.085,
      "length": 2.094,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -2.894,
        5.31
      ],
      "p2": [
        -4.722,
        6.331
      ],
      "start": [
        -2.894,
        5.31
      ],
      "end": [
        -4.722,
        6.331
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -2.8068428927582016,
          5.3100762725736566
        ],
        [
          -4.652433294858427,
          6.341170854316293
        ],
        [
          -4.7907926437761,
          6.321103702872265
        ],
        [
          -2.9809951107901065,
          5.310005883881923
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.829,
      "double_sided": true,
      "residuals": {
        "count": 5430,
        "mean_abs_error_m": 0.0225,
        "rmse_m": 0.0416,
        "estimated_thickness_m": 0.0815
      }
    },
    {
      "id": "W_Level_00_20",
      "name": "Interior Wall 20",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.51,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -7.84,
        2.453
      ],
      "p2": [
        -9.159,
        3.189
      ],
      "start": [
        -7.84,
        2.453
      ],
      "end": [
        -9.159,
        3.189
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -7.869590534671985,
          2.5561941339005196
        ],
        [
          -9.188152245515068,
          3.2928482876046483
        ],
        [
          -9.129591070709834,
          3.0860184328799725
        ],
        [
          -7.811029359866752,
          2.3493642791758442
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.688,
      "double_sided": false,
      "residuals": {
        "count": 2746,
        "mean_abs_error_m": 0.0429,
        "rmse_m": 0.0553,
        "estimated_thickness_m": 0.211
      }
    },
    {
      "id": "W_Level_00_21",
      "name": "Interior Wall 21",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.446,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -5.163,
        12.973
      ],
      "p2": [
        -5.868,
        11.711
      ],
      "start": [
        -5.163,
        12.973
      ],
      "end": [
        -5.868,
        11.711
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -5.228975318054635,
          13.010549554753112
        ],
        [
          -5.971346721491744,
          11.681754348922823
        ],
        [
          -5.764516866767068,
          11.740315523728057
        ],
        [
          -5.096279803289679,
          12.936415214793392
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.833,
      "double_sided": false,
      "residuals": {
        "count": 1999,
        "mean_abs_error_m": 0.0247,
        "rmse_m": 0.0448,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_22",
      "name": "Interior Wall 22",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.615,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -2.408,
        7.162
      ],
      "p2": [
        -3.817,
        7.95
      ],
      "start": [
        -2.408,
        7.162
      ],
      "end": [
        -3.817,
        7.95
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -2.4370595158481727,
          7.265748479251755
        ],
        [
          -3.8286808224754982,
          8.043219573308258
        ],
        [
          -3.8059125167844954,
          7.856386481335875
        ],
        [
          -2.3784983410429383,
          7.058918624527079
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.583,
      "double_sided": false,
      "residuals": {
        "count": 3619,
        "mean_abs_error_m": 0.0483,
        "rmse_m": 0.0618,
        "estimated_thickness_m": 0.1764
      }
    },
    {
      "id": "W_Level_00_23",
      "name": "Interior Wall 23",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.219,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -9.711,
        9.217
      ],
      "p2": [
        -10.306,
        8.153
      ],
      "start": [
        -9.711,
        9.217
      ],
      "end": [
        -10.306,
        8.153
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -9.740709034949482,
          9.320018624478092
        ],
        [
          -10.335074055866645,
          8.256144953359707
        ],
        [
          -10.276512881061413,
          8.04931509863503
        ],
        [
          -9.682147860144248,
          9.113188769753418
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.347,
      "double_sided": false,
      "residuals": {
        "count": 2389,
        "mean_abs_error_m": 0.0542,
        "rmse_m": 0.0651,
        "estimated_thickness_m": 0.2409
      }
    },
    {
      "id": "W_Level_00_24",
      "name": "Interior Wall 24",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.32,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -4.496,
        9.442
      ],
      "p2": [
        -3.343,
        8.798
      ],
      "start": [
        -4.496,
        9.442
      ],
      "end": [
        -3.343,
        8.798
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -4.4873210678035695,
          9.350367880154337
        ],
        [
          -3.4287941552224432,
          8.75898998669047
        ],
        [
          -3.2577571696119993,
          8.837547924247996
        ],
        [
          -4.503978395840924,
          9.533786890681206
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.542,
      "double_sided": false,
      "residuals": {
        "count": 1896,
        "mean_abs_error_m": 0.0361,
        "rmse_m": 0.0547,
        "estimated_thickness_m": 0.1905
      }
    },
    {
      "id": "W_Level_00_25",
      "name": "Interior Wall 25",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.366,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -7.602,
        13.146
      ],
      "p2": [
        -8.268,
        11.953
      ],
      "start": [
        -7.602,
        13.146
      ],
      "end": [
        -8.268,
        11.953
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -7.704987281444081,
          13.116544382573407
        ],
        [
          -8.29730648210425,
          12.056332593010396
        ],
        [
          -8.238745307299016,
          11.849502738285722
        ],
        [
          -7.498157426719406,
          13.17510555737864
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.778,
      "double_sided": false,
      "residuals": {
        "count": 3461,
        "mean_abs_error_m": 0.0441,
        "rmse_m": 0.0581,
        "estimated_thickness_m": 0.168
      }
    },
    {
      "id": "W_Level_00_26",
      "name": "Interior Wall 26",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.132,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -4.457,
        4.887
      ],
      "p2": [
        -3.905,
        5.875
      ],
      "start": [
        -4.457,
        4.887
      ],
      "end": [
        -3.905,
        5.875
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -4.390417070221829,
          4.849975294016942
        ],
        [
          -3.859275319755672,
          5.800683535697651
        ],
        [
          -3.9505141312536787,
          5.949022604308827
        ],
        [
          -4.523112584986785,
          4.924109633976664
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.8,
      "double_sided": false,
      "residuals": {
        "count": 2439,
        "mean_abs_error_m": 0.0445,
        "rmse_m": 0.0539,
        "estimated_thickness_m": 0.1642
      }
    },
    {
      "id": "W_Level_00_27",
      "name": "Interior Wall 27",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.795,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -12.313,
        4.948
      ],
      "p2": [
        -13.88,
        5.824
      ],
      "start": [
        -12.313,
        4.948
      ],
      "end": [
        -13.88,
        5.824
      ],
      "base_elevation": -8.608,
      "openings": [
        {
          "id": "OP_W_Level_00_27_C1",
          "name": "Corner Door W_Level_00_27_1",
          "type": "Door",
          "offset": 1.356,
          "width": 0.818,
          "height": 1.986,
          "sill_z": -8.608
        }
      ],
      "mitred_polygon": [
        [
          -12.276140698438503,
          5.014788722847189
        ],
        [
          -13.72503112610615,
          5.8242549336634255
        ],
        [
          -14.035747600942866,
          5.8237331434319195
        ],
        [
          -12.350275038398223,
          4.882093208082233
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.733,
      "double_sided": false,
      "residuals": {
        "count": 2720,
        "mean_abs_error_m": 0.0465,
        "rmse_m": 0.0597,
        "estimated_thickness_m": 0.2192
      }
    },
    {
      "id": "W_Level_00_29",
      "name": "Interior Wall 29",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.769,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -7.04,
        12.832
      ],
      "p2": [
        -6.665,
        13.504
      ],
      "start": [
        -7.04,
        12.832
      ],
      "end": [
        -6.665,
        13.504
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -7.010686208771845,
          12.728652208169063
        ],
        [
          -6.635482950226418,
          13.4002409693454
        ],
        [
          -6.6940441250316525,
          13.607070824070075
        ],
        [
          -7.069247383577081,
          12.935482062893737
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.812,
      "double_sided": false,
      "residuals": {
        "count": 929,
        "mean_abs_error_m": 0.0173,
        "rmse_m": 0.0381,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_30",
      "name": "Interior Wall 30",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.656,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -9.159,
        3.189
      ],
      "p2": [
        -9.479,
        2.617
      ],
      "start": [
        -9.159,
        3.189
      ],
      "end": [
        -9.479,
        2.617
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -9.188152245515068,
          3.2928482876046483
        ],
        [
          -9.508192591211918,
          2.719997454362295
        ],
        [
          -9.449631416406683,
          2.5131675996376193
        ],
        [
          -9.129591070709834,
          3.0860184328799725
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.625,
      "double_sided": false,
      "residuals": {
        "count": 1120,
        "mean_abs_error_m": 0.0349,
        "rmse_m": 0.0548,
        "estimated_thickness_m": 0.1889
      }
    },
    {
      "id": "W_Level_00_31",
      "name": "Interior Wall 31",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.65,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -6.088,
        13.181
      ],
      "p2": [
        -5.771,
        13.748
      ],
      "start": [
        -6.088,
        13.181
      ],
      "end": [
        -5.771,
        13.748
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -6.058464986340596,
          13.077872530793815
        ],
        [
          -5.704603250090739,
          13.711261393132215
        ],
        [
          -5.837298764855695,
          13.785395733091935
        ],
        [
          -6.11702616114583,
          13.28470238551849
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.833,
      "double_sided": false,
      "residuals": {
        "count": 804,
        "mean_abs_error_m": 0.0145,
        "rmse_m": 0.0328,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_32",
      "name": "Interior Wall 32",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.568,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -9.216,
        8.94
      ],
      "p2": [
        -9.711,
        9.217
      ],
      "start": [
        -9.216,
        8.94
      ],
      "end": [
        -9.711,
        9.217
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -9.245077937913589,
          9.043119406691027
        ],
        [
          -9.740709034949482,
          9.320018624478092
        ],
        [
          -9.682147860144248,
          9.113188769753418
        ],
        [
          -9.186516763108354,
          8.836289551966352
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.667,
      "double_sided": false,
      "residuals": {
        "count": 787,
        "mean_abs_error_m": 0.0233,
        "rmse_m": 0.0384,
        "estimated_thickness_m": 0.1688
      }
    },
    {
      "id": "W_Level_00_33",
      "name": "Interior Wall 33",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.661,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -6.665,
        13.504
      ],
      "p2": [
        -6.088,
        13.181
      ],
      "start": [
        -6.665,
        13.504
      ],
      "end": [
        -6.088,
        13.181
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -6.635482950226418,
          13.400240969345399
        ],
        [
          -6.058464986340596,
          13.077872530793814
        ],
        [
          -6.11702616114583,
          13.284702385518491
        ],
        [
          -6.6940441250316525,
          13.607070824070075
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.833,
      "double_sided": false,
      "residuals": {
        "count": 790,
        "mean_abs_error_m": 0.0186,
        "rmse_m": 0.0418,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_34",
      "name": "Interior Wall 34",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.791,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -2.872,
        6.972
      ],
      "p2": [
        -2.181,
        6.586
      ],
      "start": [
        -2.872,
        6.972
      ],
      "end": [
        -2.181,
        6.586
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -2.9086230787845024,
          6.905341398464198
        ],
        [
          -2.284512484193058,
          6.556663245522401
        ],
        [
          -2.0776826294683812,
          6.615224420327635
        ],
        [
          -2.8344887388247817,
          7.038036913229154
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.75,
      "double_sided": false,
      "residuals": {
        "count": 912,
        "mean_abs_error_m": 0.0293,
        "rmse_m": 0.0509,
        "estimated_thickness_m": 0.152
      }
    }
  ],
  "columns": [
    {
      "id": "COL_Level_00_01",
      "name": "Structural Column 01",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "shape": "rectangular",
      "center": [
        -7.949,
        10.523
      ],
      "width": 0.322,
      "depth": 0.202,
      "radius": 0.131,
      "base_z": -8.608,
      "height": 2.474,
      "rotation_deg": 60.81,
      "point_count": 754
    },
    {
      "id": "COL_Level_00_02",
      "name": "Structural Column 02",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "shape": "rectangular",
      "center": [
        -7.025,
        12.522
      ],
      "width": 0.238,
      "depth": 0.282,
      "radius": 0.13,
      "base_z": -8.608,
      "height": 2.474,
      "rotation_deg": 60.81,
      "point_count": 586
    },
    {
      "id": "COL_Level_00_03",
      "name": "Structural Column 03",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "shape": "rectangular",
      "center": [
        -5.672,
        12.74
      ],
      "width": 0.307,
      "depth": 0.224,
      "radius": 0.133,
      "base_z": -8.608,
      "height": 2.474,
      "rotation_deg": 60.81,
      "point_count": 530
    },
    {
      "id": "COL_Level_00_04",
      "name": "Structural Column 04",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "shape": "rectangular",
      "center": [
        -5.459,
        7.025
      ],
      "width": 0.564,
      "depth": 0.235,
      "radius": 0.2,
      "base_z": -8.608,
      "height": 2.474,
      "rotation_deg": 60.81,
      "point_count": 1056
    },
    {
      "id": "COL_Level_00_05",
      "name": "Structural Column 05",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "shape": "rectangular",
      "center": [
        -5.377,
        13.397
      ],
      "width": 0.345,
      "depth": 0.527,
      "radius": 0.218,
      "base_z": -8.608,
      "height": 2.474,
      "rotation_deg": 60.81,
      "point_count": 799
    },
    {
      "id": "COL_Level_00_06",
      "name": "Structural Column 06",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "shape": "rectangular",
      "center": [
        -3.909,
        8.611
      ],
      "width": 0.438,
      "depth": 0.4,
      "radius": 0.209,
      "base_z": -8.608,
      "height": 2.474,
      "rotation_deg": 60.81,
      "point_count": 795
    },
    {
      "id": "COL_Level_00_07",
      "name": "Structural Column 07",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "shape": "rectangular",
      "center": [
        -3.283,
        8.056
      ],
      "width": 0.186,
      "depth": 0.377,
      "radius": 0.141,
      "base_z": -8.608,
      "height": 2.474,
      "rotation_deg": 60.81,
      "point_count": 532
    }
  ],
  "beams": [
    {
      "id": "BEAM_Level_00_01",
      "name": "Structural Beam 01",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "start": [
        -11.914,
        8.657,
        -6.223
      ],
      "end": [
        -13.42,
        5.96,
        -6.223
      ],
      "width": 0.097,
      "depth": 0.403,
      "length": 3.089,
      "top_z": -6.223,
      "bottom_z": -6.626,
      "justification": "top",
      "point_count": 575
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
      "base_z": -8.4,
      "height": 0.998,
      "area_m2": 1.207,
      "polygon": [
        [
          -7.96,
          25.936
        ],
        [
          -8.179,
          26.154
        ],
        [
          -8.481,
          26.418
        ],
        [
          -11.183,
          27.841
        ],
        [
          -11.296,
          27.887
        ],
        [
          -11.619,
          27.965
        ],
        [
          -11.626,
          27.967
        ],
        [
          -11.664,
          27.974
        ],
        [
          -11.685,
          27.968
        ],
        [
          -11.724,
          27.912
        ],
        [
          -11.75,
          27.864
        ],
        [
          -11.812,
          27.736
        ],
        [
          -11.805,
          27.721
        ],
        [
          -8.014,
          25.931
        ],
        [
          -7.97,
          25.917
        ]
      ],
      "point_count": 1482
    },
    {
      "id": "CUST_Level_00_02",
      "name": "AsBuilt MechanicalEquipment 02",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.425,
      "height": 1.812,
      "area_m2": 0.585,
      "polygon": [
        [
          -12.779,
          4.758
        ],
        [
          -12.784,
          4.397
        ],
        [
          -12.778,
          4.393
        ],
        [
          -12.703,
          4.347
        ],
        [
          -12.59,
          4.296
        ],
        [
          -11.526,
          4.031
        ],
        [
          -11.292,
          4.289
        ],
        [
          -11.286,
          4.298
        ],
        [
          -11.287,
          4.317
        ],
        [
          -11.289,
          4.322
        ],
        [
          -11.345,
          4.35
        ],
        [
          -11.78,
          4.51
        ],
        [
          -11.893,
          4.551
        ],
        [
          -12.042,
          4.603
        ],
        [
          -12.074,
          4.612
        ],
        [
          -12.243,
          4.658
        ],
        [
          -12.389,
          4.693
        ]
      ],
      "point_count": 929
    },
    {
      "id": "CUST_Level_00_03",
      "name": "AsBuilt Furniture 03",
      "category": "Furniture",
      "revit_category": "OST_Furniture",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.427,
      "height": 1.236,
      "area_m2": 0.373,
      "polygon": [
        [
          -14.474,
          20.677
        ],
        [
          -14.625,
          20.555
        ],
        [
          -14.574,
          20.513
        ],
        [
          -14.36,
          20.365
        ],
        [
          -14.278,
          20.318
        ],
        [
          -14.077,
          20.222
        ],
        [
          -13.988,
          20.194
        ],
        [
          -13.97,
          20.219
        ],
        [
          -13.801,
          20.457
        ],
        [
          -13.764,
          20.51
        ],
        [
          -13.612,
          20.767
        ],
        [
          -13.597,
          20.809
        ],
        [
          -13.604,
          20.859
        ],
        [
          -13.862,
          20.829
        ],
        [
          -14.172,
          20.771
        ]
      ],
      "point_count": 662
    },
    {
      "id": "CUST_Level_00_04",
      "name": "AsBuilt SanitaryTerminal 04",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.425,
      "height": 0.59,
      "area_m2": 0.317,
      "polygon": [
        [
          -9.943,
          3.157
        ],
        [
          -9.932,
          3.372
        ],
        [
          -9.941,
          3.419
        ],
        [
          -9.964,
          3.441
        ],
        [
          -9.966,
          3.442
        ],
        [
          -10.023,
          3.474
        ],
        [
          -10.085,
          3.508
        ],
        [
          -10.545,
          3.752
        ],
        [
          -10.938,
          3.957
        ],
        [
          -11.033,
          4.006
        ],
        [
          -11.038,
          4.006
        ],
        [
          -11.051,
          4.003
        ],
        [
          -11.194,
          3.852
        ],
        [
          -11.173,
          3.834
        ],
        [
          -10.587,
          3.506
        ],
        [
          -10.051,
          3.207
        ],
        [
          -10.019,
          3.191
        ]
      ],
      "point_count": 492
    },
    {
      "id": "CUST_Level_00_05",
      "name": "AsBuilt MechanicalEquipment 05",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -7.013,
      "height": 0.506,
      "area_m2": 0.186,
      "polygon": [
        [
          -6.079,
          9.493
        ],
        [
          -5.905,
          9.481
        ],
        [
          -5.896,
          9.49
        ],
        [
          -5.849,
          9.55
        ],
        [
          -5.777,
          9.664
        ],
        [
          -5.782,
          9.702
        ],
        [
          -5.796,
          9.759
        ],
        [
          -5.877,
          9.916
        ],
        [
          -5.946,
          9.962
        ],
        [
          -6.108,
          9.981
        ],
        [
          -6.147,
          9.952
        ],
        [
          -6.212,
          9.882
        ],
        [
          -6.223,
          9.866
        ],
        [
          -6.256,
          9.813
        ],
        [
          -6.263,
          9.764
        ],
        [
          -6.268,
          9.724
        ],
        [
          -6.267,
          9.64
        ],
        [
          -6.266,
          9.634
        ],
        [
          -6.207,
          9.574
        ],
        [
          -6.164,
          9.538
        ],
        [
          -6.154,
          9.531
        ],
        [
          -6.105,
          9.497
        ]
      ],
      "point_count": 394
    },
    {
      "id": "CUST_Level_00_06",
      "name": "AsBuilt MechanicalEquipment 06",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -7.814,
      "height": 0.617,
      "area_m2": 0.415,
      "polygon": [
        [
          -11.019,
          18.058
        ],
        [
          -10.941,
          18.326
        ],
        [
          -10.949,
          18.398
        ],
        [
          -10.968,
          18.458
        ],
        [
          -11.07,
          18.521
        ],
        [
          -11.657,
          18.653
        ],
        [
          -11.751,
          18.646
        ],
        [
          -11.771,
          18.616
        ],
        [
          -11.781,
          18.588
        ],
        [
          -11.795,
          18.544
        ],
        [
          -11.802,
          18.439
        ],
        [
          -11.78,
          18.38
        ],
        [
          -11.763,
          18.334
        ],
        [
          -11.703,
          18.243
        ],
        [
          -11.663,
          18.187
        ],
        [
          -11.611,
          18.136
        ],
        [
          -11.579,
          18.113
        ],
        [
          -11.555,
          18.098
        ],
        [
          -11.463,
          18.045
        ],
        [
          -11.428,
          18.026
        ],
        [
          -11.375,
          18.007
        ],
        [
          -11.273,
          17.991
        ],
        [
          -11.226,
          17.994
        ],
        [
          -11.177,
          17.998
        ],
        [
          -11.153,
          18.001
        ],
        [
          -11.079,
          18.026
        ],
        [
          -11.04,
          18.042
        ]
      ],
      "point_count": 333
    },
    {
      "id": "CUST_Level_00_07",
      "name": "AsBuilt SanitaryTerminal 07",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.426,
      "height": 0.421,
      "area_m2": 0.397,
      "polygon": [
        [
          -4.84,
          9.368
        ],
        [
          -4.772,
          9.413
        ],
        [
          -4.528,
          9.826
        ],
        [
          -4.499,
          9.941
        ],
        [
          -4.528,
          10.024
        ],
        [
          -4.569,
          10.066
        ],
        [
          -4.835,
          10.219
        ],
        [
          -4.883,
          10.228
        ],
        [
          -4.907,
          10.201
        ],
        [
          -4.933,
          10.173
        ],
        [
          -5.101,
          9.936
        ],
        [
          -5.213,
          9.683
        ],
        [
          -5.236,
          9.622
        ],
        [
          -5.219,
          9.574
        ],
        [
          -5.178,
          9.496
        ],
        [
          -4.878,
          9.372
        ],
        [
          -4.849,
          9.368
        ]
      ],
      "point_count": 326
    },
    {
      "id": "CUST_Level_00_08",
      "name": "AsBuilt SanitaryTerminal 08",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.208,
      "height": 0.333,
      "area_m2": 0.18,
      "polygon": [
        [
          -9.075,
          13.672
        ],
        [
          -9.203,
          13.304
        ],
        [
          -9.155,
          13.14
        ],
        [
          -9.024,
          13.13
        ],
        [
          -8.972,
          13.13
        ],
        [
          -8.93,
          13.139
        ],
        [
          -8.88,
          13.181
        ],
        [
          -8.675,
          13.426
        ],
        [
          -8.685,
          13.438
        ],
        [
          -8.771,
          13.525
        ],
        [
          -8.872,
          13.577
        ]
      ],
      "point_count": 157
    },
    {
      "id": "CUST_Level_00_09",
      "name": "AsBuilt SanitaryTerminal 09",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.395,
      "height": 0.499,
      "area_m2": 0.185,
      "polygon": [
        [
          -2.902,
          7.862
        ],
        [
          -2.83,
          7.703
        ],
        [
          -2.566,
          7.522
        ],
        [
          -2.477,
          7.525
        ],
        [
          -2.474,
          7.53
        ],
        [
          -2.426,
          7.626
        ],
        [
          -2.33,
          7.826
        ],
        [
          -2.359,
          7.87
        ],
        [
          -2.633,
          8.006
        ],
        [
          -2.673,
          8.018
        ],
        [
          -2.72,
          8.025
        ],
        [
          -2.779,
          8.013
        ],
        [
          -2.858,
          7.959
        ]
      ],
      "point_count": 154
    }
  ],
  "doors": [
    {
      "id": "OP_W_Level_00_02_M1",
      "name": "Merged Door W_Level_00_02_1",
      "host": "W_Level_00_02",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 2.903,
      "width": 0.945,
      "height": 2.134,
      "sill_z": -8.608,
      "pos": [
        -5.272,
        8.053,
        -8.608
      ]
    },
    {
      "id": "OP_W_Level_00_09_1",
      "name": "Detected Door W_Level_00_09_1",
      "host": "W_Level_00_09",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 1.95,
      "width": 0.7,
      "height": 2.044,
      "sill_z": -8.608,
      "pos": [
        -8.859,
        9.578,
        -8.608
      ]
    },
    {
      "id": "OP_W_Level_00_11_C2",
      "name": "Corner Door W_Level_00_11_2",
      "host": "W_Level_00_11",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 3.74,
      "width": 1.083,
      "height": 2.032,
      "sill_z": -8.608,
      "pos": [
        -9.603,
        12.044,
        -8.608
      ]
    },
    {
      "id": "OP_W_Level_00_27_C1",
      "name": "Corner Door W_Level_00_27_1",
      "host": "W_Level_00_27",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 1.356,
      "width": 0.818,
      "height": 1.986,
      "sill_z": -8.608,
      "pos": [
        -13.497,
        5.61,
        -8.608
      ]
    }
  ],
  "windows": [
    {
      "id": "WIN_W_Level_00_10_1",
      "name": "Detected Window W_Level_00_10_1",
      "host": "W_Level_00_10",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Window",
      "offset": 1.7,
      "width": 1.2,
      "height": 1.445,
      "sill_z": -7.699,
      "pos": [
        -9.329,
        10.485,
        -7.699
      ]
    },
    {
      "id": "WIN_W_Level_00_11_1",
      "name": "Detected Window W_Level_00_11_1",
      "host": "W_Level_00_11",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Window",
      "offset": 1.15,
      "width": 1.9,
      "height": 1.317,
      "sill_z": -7.678,
      "pos": [
        -10.867,
        9.783,
        -7.678
      ]
    }
  ],
  "spaces": [
    {
      "id": "SPACE_Level_00_01",
      "name": "Room Level_00_01",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "area_m2": 17.76,
      "elevation": -8.608,
      "height": 2.474,
      "polygon": [
        [
          -5.677,
          0.698
        ],
        [
          -3.131,
          5.255
        ],
        [
          -3.916,
          5.694
        ],
        [
          -4.443,
          4.752
        ],
        [
          -4.6,
          4.839
        ],
        [
          -4.073,
          5.782
        ],
        [
          -4.702,
          6.133
        ],
        [
          -4.965,
          5.662
        ],
        [
          -5.122,
          5.75
        ],
        [
          -3.454,
          8.735
        ],
        [
          -4.397,
          9.262
        ],
        [
          -8.085,
          2.662
        ],
        [
          -7.927,
          2.575
        ],
        [
          -5.645,
          6.66
        ],
        [
          -5.488,
          6.572
        ],
        [
          -8.034,
          2.015
        ]
      ]
    },
    {
      "id": "SPACE_Level_00_02",
      "name": "Room Level_00_02",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "area_m2": 2.85,
      "elevation": -8.608,
      "height": 2.474,
      "polygon": [
        [
          -2.391,
          7.317
        ],
        [
          -1.426,
          9.045
        ],
        [
          -2.683,
          9.748
        ],
        [
          -3.648,
          8.019
        ]
      ]
    },
    {
      "id": "SPACE_Level_00_03",
      "name": "Room Level_00_03",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "area_m2": 3.11,
      "elevation": -8.608,
      "height": 2.474,
      "polygon": [
        [
          -9.241,
          9.081
        ],
        [
          -8.714,
          10.024
        ],
        [
          -10.128,
          10.814
        ],
        [
          -11.269,
          8.772
        ],
        [
          -10.327,
          8.245
        ],
        [
          -9.712,
          9.345
        ]
      ]
    },
    {
      "id": "SPACE_Level_00_04",
      "name": "Room Level_00_04",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "area_m2": 2.04,
      "elevation": -8.608,
      "height": 2.474,
      "polygon": [
        [
          -8.377,
          12.104
        ],
        [
          -7.762,
          13.204
        ],
        [
          -9.176,
          13.994
        ],
        [
          -9.791,
          12.894
        ]
      ]
    }
  ],
  "qa_metrics": {
    "00_Ground_Floor": {
      "floor_z": -8.608,
      "ceiling_z": -6.134,
      "walls": 32,
      "columns": 7,
      "beams": 1,
      "doors": 4,
      "windows": 2,
      "wall_cloud_recall_10cm": 0.7809,
      "mean_surface_support": 0.642
    }
  },
  "plumbing_fixtures": [],
  "casework": [],
  "source_point_cloud": "C:\\Users\\ChristopherAllen\\OneDrive - Reisource\\PROJECTS\\NYC\\NY-245 E 25 15F\\245+E+25_15F.e57"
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
