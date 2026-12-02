# -*- coding: utf-8 -*-
"""
reisource_scan2bim — Native Autodesk Revit 2024–2027 Automation Generator
Generated: 2026-12-02T05:08:27.898460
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
      "name": "LowDivider Wall 01",
      "type": "LowDivider",
      "thickness": 0.298,
      "length": 11.972,
      "base_z": -8.608,
      "height": 1.155,
      "p1": [
        -11.845,
        9.467
      ],
      "p2": [
        -22.296,
        15.306
      ],
      "start": [
        -11.845,
        9.467
      ],
      "end": [
        -22.296,
        15.306
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -11.890498099281356,
          9.66358640275688
        ],
        [
          -22.15739455566113,
          15.399496870994668
        ],
        [
          -22.435432394820804,
          15.213478162270462
        ],
        [
          -11.799258288799077,
          9.271259629539507
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.81,
      "double_sided": true,
      "residuals": {
        "count": 6234,
        "mean_abs_error_m": 0.0096,
        "rmse_m": 0.0226,
        "estimated_thickness_m": 0.2976
      }
    },
    {
      "id": "W_Level_00_02",
      "name": "Exterior Wall 02",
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
      "id": "W_Level_00_03",
      "name": "LowDivider Wall 03",
      "type": "LowDivider",
      "thickness": 0.152,
      "length": 11.066,
      "base_z": -8.608,
      "height": 1.184,
      "p1": [
        -22.296,
        15.306
      ],
      "p2": [
        -16.899,
        24.967
      ],
      "start": [
        -22.296,
        15.306
      ],
      "end": [
        -16.899,
        24.967
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -22.157394555661135,
          15.399496870994668
        ],
        [
          -16.87013633050119,
          24.863335791851586
        ],
        [
          -16.928697505306424,
          25.07016564657626
        ],
        [
          -22.4354323948208,
          15.213478162270462
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.833,
      "double_sided": false,
      "residuals": {
        "count": 4782,
        "mean_abs_error_m": 0.0081,
        "rmse_m": 0.0157,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_04",
      "name": "Interior Wall 04",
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
          "id": "OP_W_Level_00_04_M1",
          "name": "Merged Door W_Level_00_04_1",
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
      "id": "W_Level_00_05",
      "name": "Exterior Wall 05",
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
      "id": "W_Level_00_06",
      "name": "LowDivider Wall 06",
      "type": "LowDivider",
      "thickness": 0.152,
      "length": 5.287,
      "base_z": -8.608,
      "height": 1.383,
      "p1": [
        -14.237,
        11.905
      ],
      "p2": [
        -11.658,
        16.521
      ],
      "start": [
        -14.237,
        11.905
      ],
      "end": [
        -11.658,
        16.521
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -14.170547681208394,
          11.868096786959285
        ],
        [
          -11.62898796095962,
          16.417318855538124
        ],
        [
          -11.687549135764854,
          16.624148710262798
        ],
        [
          -14.303243195973348,
          11.942231126919005
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.81,
      "double_sided": false,
      "residuals": {
        "count": 2910,
        "mean_abs_error_m": 0.0197,
        "rmse_m": 0.0385,
        "estimated_thickness_m": 0.1001
      }
    },
    {
      "id": "W_Level_00_07",
      "name": "Exterior Wall 07",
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
      "id": "W_Level_00_08",
      "name": "Exterior Wall 08",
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
      "id": "W_Level_00_09",
      "name": "LowDivider Wall 09",
      "type": "LowDivider",
      "thickness": 0.152,
      "length": 5.27,
      "base_z": -8.608,
      "height": 1.168,
      "p1": [
        -14.252,
        23.487
      ],
      "p2": [
        -11.681,
        28.088
      ],
      "start": [
        -14.252,
        23.487
      ],
      "end": [
        -11.681,
        28.088
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -14.222235502492724,
          23.38400636228561
        ],
        [
          -11.651917203162855,
          27.9847043657301
        ],
        [
          -11.710478377968089,
          28.191534220454773
        ],
        [
          -14.280796677297959,
          23.590836217010285
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.833,
      "double_sided": false,
      "residuals": {
        "count": 1792,
        "mean_abs_error_m": 0.0089,
        "rmse_m": 0.0178,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_10",
      "name": "LowDivider Wall 10",
      "type": "LowDivider",
      "thickness": 0.152,
      "length": 4.796,
      "base_z": -8.608,
      "height": 1.182,
      "p1": [
        -11.681,
        28.088
      ],
      "p2": [
        -7.494,
        25.749
      ],
      "start": [
        -11.681,
        28.088
      ],
      "end": [
        -7.494,
        25.749
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -11.651917203162855,
          27.9847043657301
        ],
        [
          -7.531003969277007,
          25.682432256785486
        ],
        [
          -7.456869629317287,
          25.81512777155044
        ],
        [
          -11.710478377968089,
          28.191534220454773
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.818,
      "double_sided": false,
      "residuals": {
        "count": 1589,
        "mean_abs_error_m": 0.0102,
        "rmse_m": 0.0197,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_11",
      "name": "Interior Wall 11",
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
      "id": "W_Level_00_12",
      "name": "Exterior Wall 12",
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
      "id": "W_Level_00_13",
      "name": "Exterior Wall 13",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 3.277,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -11.658,
        16.521
      ],
      "p2": [
        -8.797,
        14.922
      ],
      "start": [
        -11.658,
        16.521
      ],
      "end": [
        -8.797,
        14.922
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -11.62898796095962,
          16.417318855538124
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
          -11.687549135764854,
          16.624148710262798
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.756,
      "double_sided": false,
      "residuals": {
        "count": 4350,
        "mean_abs_error_m": 0.0194,
        "rmse_m": 0.0342,
        "estimated_thickness_m": 0.1901
      }
    },
    {
      "id": "W_Level_00_14",
      "name": "Exterior Wall 14",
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
          "id": "OP_W_Level_00_14_1",
          "name": "Detected Door W_Level_00_14_1",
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
      "id": "W_Level_00_15",
      "name": "Exterior Wall 15",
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
          "id": "WIN_W_Level_00_15_1",
          "name": "Detected Window W_Level_00_15_1",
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
      "id": "W_Level_00_16",
      "name": "LowDivider Wall 16",
      "type": "LowDivider",
      "thickness": 0.152,
      "length": 3.033,
      "base_z": -8.608,
      "height": 1.181,
      "p1": [
        -16.899,
        24.967
      ],
      "p2": [
        -14.252,
        23.487
      ],
      "start": [
        -16.899,
        24.967
      ],
      "end": [
        -14.252,
        23.487
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -16.87013633050119,
          24.863335791851586
        ],
        [
          -14.222235502492724,
          23.38400636228561
        ],
        [
          -14.280796677297959,
          23.590836217010285
        ],
        [
          -16.928697505306424,
          25.07016564657626
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.833,
      "double_sided": false,
      "residuals": {
        "count": 1195,
        "mean_abs_error_m": 0.0112,
        "rmse_m": 0.0236,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_17",
      "name": "Exterior Wall 17",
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
          "id": "WIN_W_Level_00_17_1",
          "name": "Detected Window W_Level_00_17_1",
          "type": "Window",
          "offset": 1.15,
          "width": 1.9,
          "height": 1.317,
          "sill_z": -7.678
        },
        {
          "id": "OP_W_Level_00_17_C2",
          "name": "Corner Door W_Level_00_17_2",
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
      "id": "W_Level_00_18",
      "name": "Exterior Wall 18",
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
      "id": "W_Level_00_19",
      "name": "Interior Wall 19",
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
      "id": "W_Level_00_20",
      "name": "Exterior Wall 20",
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
      "id": "W_Level_00_21",
      "name": "Exterior Wall 21",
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
      "id": "W_Level_00_23",
      "name": "Exterior Wall 23",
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
      "id": "W_Level_00_24",
      "name": "Interior Wall 24",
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
      "id": "W_Level_00_25",
      "name": "Interior Wall 25",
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
      "id": "W_Level_00_26",
      "name": "Interior Wall 26",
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
      "id": "W_Level_00_27",
      "name": "Interior Wall 27",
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
      "id": "W_Level_00_28",
      "name": "Interior Wall 28",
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
      "id": "W_Level_00_29",
      "name": "Interior Wall 29",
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
      "id": "W_Level_00_30",
      "name": "Interior Wall 30",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.249,
      "base_z": -8.608,
      "height": 2.474,
      "p1": [
        -9.696,
        9.242
      ],
      "p2": [
        -10.305,
        8.153
      ],
      "start": [
        -9.696,
        9.242
      ],
      "end": [
        -10.305,
        8.153
      ],
      "base_elevation": -8.608,
      "openings": [],
      "mitred_polygon": [
        [
          -9.762825053704635,
          9.279523513597141
        ],
        [
          -10.334687055098223,
          8.255928743741908
        ],
        [
          -10.27612588029299,
          8.049098889017232
        ],
        [
          -9.63012953893968,
          9.205389173637421
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.403,
      "double_sided": false,
      "residuals": {
        "count": 2408,
        "mean_abs_error_m": 0.0541,
        "rmse_m": 0.0649,
        "estimated_thickness_m": 0.2404
      }
    },
    {
      "id": "W_Level_00_31",
      "name": "Interior Wall 31",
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
      "id": "W_Level_00_32",
      "name": "Interior Wall 32",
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
      "id": "W_Level_00_33",
      "name": "Interior Wall 33",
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
          "id": "OP_W_Level_00_33_C1",
          "name": "Corner Door W_Level_00_33_1",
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
      "id": "W_Level_00_35",
      "name": "Interior Wall 35",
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
      "id": "W_Level_00_36",
      "name": "Interior Wall 36",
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
      "id": "W_Level_00_37",
      "name": "Interior Wall 37",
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
      "id": "W_Level_00_38",
      "name": "Interior Wall 38",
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
      "id": "W_Level_00_39",
      "name": "Interior Wall 39",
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
      "name": "AsBuilt MechanicalEquipment 01",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.423,
      "height": 1.841,
      "area_m2": 0.99,
      "polygon": [
        [
          -11.424,
          3.975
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
          -11.325,
          4.341
        ],
        [
          -11.345,
          4.35
        ],
        [
          -13.323,
          5.237
        ],
        [
          -13.327,
          5.238
        ],
        [
          -13.336,
          5.228
        ],
        [
          -13.336,
          5.228
        ],
        [
          -13.339,
          5.223
        ],
        [
          -13.369,
          5.171
        ],
        [
          -13.4,
          5.086
        ],
        [
          -13.4,
          5.08
        ],
        [
          -13.395,
          5.069
        ],
        [
          -12.787,
          4.399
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
          -12.613,
          4.295
        ]
      ],
      "point_count": 1819
    },
    {
      "id": "CUST_Level_00_02",
      "name": "AsBuilt Furniture 02",
      "category": "Furniture",
      "revit_category": "OST_Furniture",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.428,
      "height": 1.238,
      "area_m2": 0.397,
      "polygon": [
        [
          -14.413,
          20.721
        ],
        [
          -14.66,
          20.577
        ],
        [
          -14.607,
          20.528
        ],
        [
          -14.36,
          20.365
        ],
        [
          -14.32,
          20.338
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
          -14.006,
          20.191
        ],
        [
          -13.988,
          20.194
        ],
        [
          -13.904,
          20.303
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
          -13.603,
          20.857
        ],
        [
          -13.604,
          20.859
        ],
        [
          -13.849,
          20.853
        ],
        [
          -14.089,
          20.811
        ]
      ],
      "point_count": 868
    },
    {
      "id": "CUST_Level_00_03",
      "name": "AsBuilt SanitaryTerminal 03",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.425,
      "height": 0.591,
      "area_m2": 0.326,
      "polygon": [
        [
          -11.272,
          3.889
        ],
        [
          -10.051,
          3.207
        ],
        [
          -9.947,
          3.154
        ],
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
          3.42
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
        ]
      ],
      "point_count": 651
    },
    {
      "id": "CUST_Level_00_04",
      "name": "AsBuilt MechanicalEquipment 04",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -7.81,
      "height": 0.611,
      "area_m2": 0.619,
      "polygon": [
        [
          -11.328,
          18.877
        ],
        [
          -11.681,
          18.722
        ],
        [
          -11.751,
          18.646
        ],
        [
          -11.792,
          18.599
        ],
        [
          -11.801,
          18.584
        ],
        [
          -11.805,
          18.524
        ],
        [
          -11.803,
          18.468
        ],
        [
          -11.793,
          18.431
        ],
        [
          -11.754,
          18.33
        ],
        [
          -11.723,
          18.273
        ],
        [
          -11.703,
          18.243
        ],
        [
          -11.689,
          18.222
        ],
        [
          -11.663,
          18.187
        ],
        [
          -11.638,
          18.162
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
          -11.317,
          17.994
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
          -11.125,
          18.009
        ],
        [
          -11.079,
          18.026
        ],
        [
          -11.04,
          18.042
        ],
        [
          -11.019,
          18.058
        ],
        [
          -10.885,
          18.321
        ],
        [
          -10.835,
          18.453
        ],
        [
          -11.043,
          18.783
        ],
        [
          -11.089,
          18.82
        ],
        [
          -11.174,
          18.862
        ]
      ],
      "point_count": 564
    },
    {
      "id": "CUST_Level_00_05",
      "name": "AsBuilt MechanicalEquipment 05",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -7.014,
      "height": 0.496,
      "area_m2": 0.188,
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
          -5.822,
          9.585
        ],
        [
          -5.783,
          9.647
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
          -5.787,
          9.726
        ],
        [
          -5.796,
          9.759
        ],
        [
          -5.847,
          9.862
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
          -6.152,
          9.963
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
          -6.211,
          9.574
        ],
        [
          -6.117,
          9.498
        ]
      ],
      "point_count": 541
    },
    {
      "id": "CUST_Level_00_06",
      "name": "AsBuilt Columns 06",
      "category": "Columns",
      "revit_category": "OST_Columns",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.374,
      "height": 1.886,
      "area_m2": 0.189,
      "polygon": [
        [
          -3.542,
          5.439
        ],
        [
          -3.731,
          5.423
        ],
        [
          -3.738,
          5.392
        ],
        [
          -3.759,
          5.221
        ],
        [
          -3.76,
          5.179
        ],
        [
          -3.759,
          5.022
        ],
        [
          -3.519,
          4.98
        ],
        [
          -3.479,
          4.973
        ],
        [
          -3.375,
          4.975
        ],
        [
          -3.326,
          5.027
        ],
        [
          -3.225,
          5.219
        ],
        [
          -3.274,
          5.273
        ],
        [
          -3.538,
          5.437
        ]
      ],
      "point_count": 478
    },
    {
      "id": "CUST_Level_00_07",
      "name": "AsBuilt SanitaryTerminal 07",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.426,
      "height": 0.422,
      "area_m2": 0.437,
      "polygon": [
        [
          -4.465,
          10.166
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
          -5.216,
          9.716
        ],
        [
          -5.236,
          9.622
        ],
        [
          -5.222,
          9.574
        ],
        [
          -5.178,
          9.496
        ],
        [
          -4.875,
          9.368
        ],
        [
          -4.84,
          9.368
        ],
        [
          -4.829,
          9.37
        ],
        [
          -4.797,
          9.385
        ],
        [
          -4.772,
          9.413
        ],
        [
          -4.749,
          9.44
        ],
        [
          -4.483,
          9.903
        ]
      ],
      "point_count": 438
    },
    {
      "id": "CUST_Level_00_08",
      "name": "AsBuilt SanitaryTerminal 08",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.306,
      "height": 0.511,
      "area_m2": 0.481,
      "polygon": [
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
          -2.115,
          8.173
        ],
        [
          -2.061,
          8.272
        ],
        [
          -1.984,
          8.433
        ],
        [
          -1.98,
          8.461
        ],
        [
          -2.042,
          8.503
        ],
        [
          -2.132,
          8.557
        ],
        [
          -2.215,
          8.6
        ],
        [
          -2.823,
          8.005
        ],
        [
          -2.858,
          7.959
        ],
        [
          -2.902,
          7.862
        ],
        [
          -2.894,
          7.798
        ]
      ],
      "point_count": 438
    },
    {
      "id": "CUST_Level_00_09",
      "name": "AsBuilt SanitaryTerminal 09",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.206,
      "height": 0.439,
      "area_m2": 0.456,
      "polygon": [
        [
          -9.203,
          13.304
        ],
        [
          -9.205,
          13.275
        ],
        [
          -9.155,
          13.14
        ],
        [
          -8.313,
          12.896
        ],
        [
          -8.272,
          12.889
        ],
        [
          -8.238,
          12.895
        ],
        [
          -8.189,
          12.941
        ],
        [
          -8.096,
          13.14
        ],
        [
          -8.223,
          13.221
        ],
        [
          -8.325,
          13.278
        ],
        [
          -8.383,
          13.311
        ],
        [
          -8.771,
          13.525
        ],
        [
          -8.872,
          13.577
        ],
        [
          -9.075,
          13.672
        ]
      ],
      "point_count": 414
    },
    {
      "id": "CUST_Level_00_10",
      "name": "AsBuilt Furniture 10",
      "category": "Furniture",
      "revit_category": "OST_Furniture",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": -8.43,
      "height": 0.541,
      "area_m2": 0.192,
      "polygon": [
        [
          -11.105,
          17.951
        ],
        [
          -11.177,
          18.192
        ],
        [
          -11.619,
          18.557
        ],
        [
          -11.652,
          18.575
        ],
        [
          -11.72,
          18.516
        ],
        [
          -11.802,
          18.439
        ],
        [
          -11.871,
          18.366
        ],
        [
          -11.847,
          18.347
        ],
        [
          -11.707,
          18.246
        ],
        [
          -11.382,
          18.06
        ]
      ],
      "point_count": 225
    }
  ],
  "doors": [
    {
      "id": "OP_W_Level_00_04_M1",
      "name": "Merged Door W_Level_00_04_1",
      "host": "W_Level_00_04",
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
      "id": "OP_W_Level_00_14_1",
      "name": "Detected Door W_Level_00_14_1",
      "host": "W_Level_00_14",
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
      "id": "OP_W_Level_00_17_C2",
      "name": "Corner Door W_Level_00_17_2",
      "host": "W_Level_00_17",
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
      "id": "OP_W_Level_00_33_C1",
      "name": "Corner Door W_Level_00_33_1",
      "host": "W_Level_00_33",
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
      "id": "WIN_W_Level_00_15_1",
      "name": "Detected Window W_Level_00_15_1",
      "host": "W_Level_00_15",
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
      "id": "WIN_W_Level_00_17_1",
      "name": "Detected Window W_Level_00_17_1",
      "host": "W_Level_00_17",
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
      "area_m2": 3.56,
      "elevation": -8.608,
      "height": 2.474,
      "polygon": [
        [
          -9.855,
          7.981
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
        ],
        [
          -9.555,
          9.257
        ],
        [
          -10.169,
          8.157
        ],
        [
          -10.012,
          8.069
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
      "walls": 37,
      "columns": 7,
      "beams": 1,
      "doors": 4,
      "windows": 2,
      "wall_cloud_recall_10cm": 0.9139,
      "mean_surface_support": 0.672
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
