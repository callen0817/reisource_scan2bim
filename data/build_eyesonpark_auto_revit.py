# -*- coding: utf-8 -*-
"""
reisource_scan2bim — Native Autodesk Revit 2024–2027 Automation Generator
Generated: 2026-12-02T04:07:00.810134
Project: EyesOnPark_Auto Scan-to-BIM Model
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
  "project": "EyesOnPark_Auto Scan-to-BIM Model",
  "target_lod": 300,
  "exact_as_built": true,
  "segmentation_backend": "geometric",
  "dominant_orientation_deg": 61.62,
  "bounds": {
    "x": [
      -8.624,
      17.828
    ],
    "y": [
      -11.05,
      12.472
    ],
    "z": [
      -0.475,
      9.858
    ]
  },
  "levels": [
    {
      "id": "Level_00",
      "name": "00_Ground_Floor",
      "elevation": -0.031
    },
    {
      "id": "Level_01",
      "name": "01_Ceiling_Level",
      "elevation": 3.881
    }
  ],
  "slabs": [
    {
      "id": "Floor_Level_00_01",
      "name": "Floor Slab 00_Ground_Floor (1)",
      "type": "InteriorFloor",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "x_min": -3.706,
      "x_max": 15.542,
      "y_min": -6.927,
      "y_max": 9.847,
      "polygon": [
        [
          14.544,
          -6.927
        ],
        [
          15.542,
          -5.08
        ],
        [
          15.234,
          -4.913
        ],
        [
          14.926,
          -4.747
        ],
        [
          15.45,
          -3.041
        ],
        [
          14.527,
          -2.542
        ],
        [
          14.693,
          -2.234
        ],
        [
          7.611,
          1.593
        ],
        [
          9.915,
          5.121
        ],
        [
          8.683,
          5.787
        ],
        [
          7.427,
          5.67
        ],
        [
          4.963,
          7.001
        ],
        [
          5.129,
          7.309
        ],
        [
          5.296,
          7.617
        ],
        [
          4.064,
          8.282
        ],
        [
          4.422,
          9.681
        ],
        [
          4.114,
          9.847
        ],
        [
          3.947,
          9.539
        ],
        [
          3.781,
          9.231
        ],
        [
          3.473,
          9.397
        ],
        [
          1.286,
          4.612
        ],
        [
          0.362,
          5.111
        ],
        [
          -1.136,
          2.34
        ],
        [
          -0.212,
          1.841
        ],
        [
          -2.707,
          -2.778
        ],
        [
          -3.015,
          -2.612
        ],
        [
          -3.706,
          -4.626
        ],
        [
          -3.398,
          -4.792
        ],
        [
          -2.732,
          -3.561
        ],
        [
          -1.808,
          -4.06
        ],
        [
          -1.642,
          -3.752
        ],
        [
          1.129,
          -5.249
        ],
        [
          0.963,
          -5.557
        ],
        [
          1.271,
          -5.723
        ],
        [
          1.437,
          -5.415
        ],
        [
          1.604,
          -5.107
        ],
        [
          2.694,
          -5.299
        ],
        [
          3.193,
          -4.375
        ],
        [
          4.117,
          -4.874
        ],
        [
          4.949,
          -3.334
        ],
        [
          11.89,
          -6.686
        ],
        [
          12.697,
          -5.929
        ]
      ],
      "elevation_top": -0.031,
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
      "x_min": -2.161,
      "x_max": 17.162,
      "y_min": -10.134,
      "y_max": 10.12,
      "polygon": [
        [
          14.708,
          -7.911
        ],
        [
          16.705,
          -4.216
        ],
        [
          16.397,
          -4.05
        ],
        [
          16.089,
          -3.883
        ],
        [
          16.754,
          -2.651
        ],
        [
          16.446,
          -2.485
        ],
        [
          15.947,
          -3.409
        ],
        [
          13.792,
          -2.244
        ],
        [
          14.624,
          -0.705
        ],
        [
          14.932,
          -0.871
        ],
        [
          15.24,
          -1.037
        ],
        [
          15.406,
          -0.729
        ],
        [
          15.572,
          -0.421
        ],
        [
          16.496,
          -0.921
        ],
        [
          17.162,
          0.311
        ],
        [
          15.123,
          0.219
        ],
        [
          13.65,
          -1.77
        ],
        [
          12.111,
          -0.938
        ],
        [
          12.277,
          -0.63
        ],
        [
          11.969,
          -0.464
        ],
        [
          11.803,
          -0.772
        ],
        [
          9.031,
          0.726
        ],
        [
          11.028,
          4.421
        ],
        [
          4.561,
          7.914
        ],
        [
          4.728,
          8.222
        ],
        [
          4.894,
          8.53
        ],
        [
          3.97,
          9.029
        ],
        [
          4.469,
          9.953
        ],
        [
          4.161,
          10.12
        ],
        [
          2.664,
          7.348
        ],
        [
          2.356,
          7.515
        ],
        [
          2.19,
          7.207
        ],
        [
          2.498,
          7.04
        ],
        [
          1.167,
          4.577
        ],
        [
          0.859,
          4.743
        ],
        [
          0.692,
          4.435
        ],
        [
          0.526,
          4.127
        ],
        [
          0.834,
          3.961
        ],
        [
          -2.161,
          -1.582
        ],
        [
          -1.237,
          -2.081
        ],
        [
          -2.069,
          -3.621
        ],
        [
          2.409,
          -5.642
        ],
        [
          2.242,
          -5.95
        ],
        [
          2.076,
          -6.258
        ],
        [
          3.616,
          -7.09
        ],
        [
          3.449,
          -7.397
        ],
        [
          3.283,
          -7.705
        ],
        [
          4.207,
          -8.205
        ],
        [
          5.538,
          -5.741
        ],
        [
          6.461,
          -6.24
        ],
        [
          7.626,
          -4.085
        ],
        [
          9.474,
          -5.083
        ],
        [
          10.139,
          -3.851
        ],
        [
          11.679,
          -4.683
        ],
        [
          10.656,
          -7.313
        ],
        [
          11.247,
          -8.428
        ],
        [
          10.415,
          -9.967
        ],
        [
          10.723,
          -10.134
        ],
        [
          11.388,
          -8.902
        ],
        [
          11.696,
          -9.068
        ],
        [
          12.004,
          -9.235
        ],
        [
          13.169,
          -7.079
        ]
      ],
      "elevation": 3.881,
      "thickness": 0.04
    }
  ],
  "walls": [
    {
      "id": "W_Level_00_01",
      "name": "Exterior Wall 01",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 13.443,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        2.685,
        4.312
      ],
      "p2": [
        14.513,
        -2.077
      ],
      "start": [
        2.685,
        4.312
      ],
      "end": [
        14.513,
        -2.077
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          2.649291394492485,
          4.245518017920169
        ],
        [
          14.409557175249839,
          -2.108223285675668
        ],
        [
          14.615538376824153,
          -2.046743658171899
        ],
        [
          2.721542181527757,
          4.37924843245921
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.419,
      "double_sided": false,
      "residuals": {
        "count": 16195,
        "mean_abs_error_m": 0.0307,
        "rmse_m": 0.052,
        "estimated_thickness_m": 0.2167
      }
    },
    {
      "id": "W_Level_00_02",
      "name": "Exterior Wall 02",
      "type": "Exterior",
      "thickness": 0.572,
      "length": 13.484,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        11.092,
        4.224
      ],
      "p2": [
        4.682,
        -7.64
      ],
      "start": [
        11.092,
        4.224
      ],
      "end": [
        4.682,
        -7.64
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_02_1",
          "name": "Detected Door W_Level_00_02_1",
          "type": "Door",
          "offset": 1.296,
          "width": 1.8,
          "height": 2.6,
          "sill_z": -0.031
        },
        {
          "id": "OP_W_Level_00_02_2",
          "name": "Detected Door W_Level_00_02_2",
          "type": "Door",
          "offset": 8.046,
          "width": 0.7,
          "height": 2.6,
          "sill_z": -0.031
        },
        {
          "id": "OP_W_Level_00_02_3",
          "name": "Detected Door W_Level_00_02_3",
          "type": "Door",
          "offset": 9.446,
          "width": 0.7,
          "height": 2.6,
          "sill_z": -0.031
        },
        {
          "id": "WIN_W_Level_00_02_4",
          "name": "Detected Window W_Level_00_02_4",
          "type": "Window",
          "offset": 10.546,
          "width": 0.7,
          "height": 2.29,
          "sill_z": 0.766
        }
      ],
      "mitred_polygon": [
        [
          10.803967095653427,
          4.292676298055681
        ],
        [
          4.466886305007207,
          -7.436752208886274
        ],
        [
          4.897884183210956,
          -7.842373743058049
        ],
        [
          11.379466547927723,
          4.154515592961987
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.498,
      "double_sided": true,
      "residuals": {
        "count": 25668,
        "mean_abs_error_m": 0.0765,
        "rmse_m": 0.1091,
        "estimated_thickness_m": 0.5497
      }
    },
    {
      "id": "W_Level_00_03",
      "name": "Exterior Wall 03",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 12.706,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        11.766,
        -6.547
      ],
      "p2": [
        0.588,
        -0.508
      ],
      "start": [
        11.766,
        -6.547
      ],
      "end": [
        0.588,
        -0.508
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          11.735587456222545,
          -6.444403273615043
        ],
        [
          0.781991554919089,
          -0.5264830498318153
        ],
        [
          0.6951738905182182,
          -0.6523433896542066
        ],
        [
          11.797067083726313,
          -6.650384475189357
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.431,
      "double_sided": false,
      "residuals": {
        "count": 15520,
        "mean_abs_error_m": 0.0446,
        "rmse_m": 0.0593,
        "estimated_thickness_m": 0.2269
      }
    },
    {
      "id": "W_Level_00_04",
      "name": "Exterior Wall 04",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 12.618,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        1.492,
        4.592
      ],
      "p2": [
        12.593,
        -1.405
      ],
      "start": [
        1.492,
        4.592
      ],
      "end": [
        12.593,
        -1.405
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_04_1",
          "name": "Detected Door W_Level_00_04_1",
          "type": "Door",
          "offset": 11.978,
          "width": 1.1,
          "height": 2.43,
          "sill_z": -0.031
        },
        {
          "id": "OP_W_Level_00_04_C2",
          "name": "Corner Door W_Level_00_04_2",
          "type": "Door",
          "offset": 0.514,
          "width": 0.968,
          "height": 2.056,
          "sill_z": -0.031
        }
      ],
      "mitred_polygon": [
        [
          1.5225985089421634,
          4.489379574112256
        ],
        [
          12.557074280787273,
          -1.4722377721399944
        ],
        [
          12.629325067822545,
          -1.3385073576009532
        ],
        [
          1.4611188814383942,
          4.69536077568657
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.438,
      "double_sided": false,
      "residuals": {
        "count": 23027,
        "mean_abs_error_m": 0.0414,
        "rmse_m": 0.0583,
        "estimated_thickness_m": 0.1834
      }
    },
    {
      "id": "W_Level_00_05",
      "name": "Interior Wall 05",
      "type": "Interior",
      "thickness": 0.122,
      "length": 9.72,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        9.141,
        -4.702
      ],
      "p2": [
        0.589,
        -0.081
      ],
      "start": [
        9.141,
        -4.702
      ],
      "end": [
        0.589,
        -0.081
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          9.170387404327125,
          -4.648055173794139
        ],
        [
          0.4672624441862517,
          0.053998806999635
        ],
        [
          0.5277123359169895,
          -0.11732760616312414
        ],
        [
          9.112396641048813,
          -4.755391427568895
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.508,
      "double_sided": true,
      "residuals": {
        "count": 19395,
        "mean_abs_error_m": 0.0334,
        "rmse_m": 0.0495,
        "estimated_thickness_m": 0.1467
      }
    },
    {
      "id": "W_Level_00_06",
      "name": "Exterior Wall 06",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 7.978,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        4.073,
        8.016
      ],
      "p2": [
        11.092,
        4.224
      ],
      "start": [
        4.073,
        8.016
      ],
      "end": [
        11.092,
        4.224
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "WIN_W_Level_00_06_1",
          "name": "Detected Window W_Level_00_06_1",
          "type": "Window",
          "offset": 7.05,
          "width": 0.7,
          "height": 1.389,
          "sill_z": 0.979
        }
      ],
      "mitred_polygon": [
        [
          4.036800899455843,
          7.94878613185139
        ],
        [
          10.803967095653427,
          4.29267629805568
        ],
        [
          11.379466547927723,
          4.154515592961987
        ],
        [
          4.1090516864911155,
          8.082516546390432
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.554,
      "double_sided": false,
      "residuals": {
        "count": 10775,
        "mean_abs_error_m": 0.0441,
        "rmse_m": 0.0621,
        "estimated_thickness_m": 0.2681
      }
    },
    {
      "id": "W_Level_00_07",
      "name": "Exterior Wall 07",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 7.519,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        4.682,
        -7.64
      ],
      "p2": [
        -1.933,
        -4.065
      ],
      "start": [
        4.682,
        -7.64
      ],
      "end": [
        -1.933,
        -4.065
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_07_1",
          "name": "Detected Door W_Level_00_07_1",
          "type": "Door",
          "offset": 3.483,
          "width": 0.7,
          "height": 2.11,
          "sill_z": -0.031
        }
      ],
      "mitred_polygon": [
        [
          4.466886305007206,
          -7.436752208886273
        ],
        [
          -1.8971332745831013,
          -3.9984511693045377
        ],
        [
          -1.9693840616183733,
          -4.132181583843579
        ],
        [
          4.897884183210957,
          -7.84237374305805
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.354,
      "double_sided": false,
      "residuals": {
        "count": 4164,
        "mean_abs_error_m": 0.0318,
        "rmse_m": 0.0437,
        "estimated_thickness_m": 0.222
      }
    },
    {
      "id": "W_Level_00_08",
      "name": "Exterior Wall 08",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 6.961,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        4.262,
        -7.045
      ],
      "p2": [
        -1.863,
        -3.736
      ],
      "start": [
        4.262,
        -7.045
      ],
      "end": [
        -1.863,
        -3.736
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          4.297626486045534,
          -6.978381551232834
        ],
        [
          -1.82675435351527,
          -3.6695505924173397
        ],
        [
          -1.899005140550542,
          -3.803281006956381
        ],
        [
          4.225375699010261,
          -7.112111965771875
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.542,
      "double_sided": false,
      "residuals": {
        "count": 8701,
        "mean_abs_error_m": 0.0405,
        "rmse_m": 0.0579,
        "estimated_thickness_m": 0.2685
      }
    },
    {
      "id": "W_Level_00_09",
      "name": "Exterior Wall 09",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 8.766,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        4.995,
        7.905
      ],
      "p2": [
        12.707,
        3.738
      ],
      "start": [
        4.995,
        7.905
      ],
      "end": [
        12.707,
        3.738
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_09_M1",
          "name": "Merged Door W_Level_00_09_1",
          "type": "Door",
          "offset": 3.845,
          "width": 1.343,
          "height": 2.134,
          "sill_z": -0.031
        }
      ],
      "mitred_polygon": [
        [
          4.958795694565441,
          7.837654900952829
        ],
        [
          12.670871654092739,
          3.6710368606791226
        ],
        [
          12.743122441128012,
          3.804767275218164
        ],
        [
          5.031046481600714,
          7.971385315491871
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.386,
      "double_sided": false,
      "residuals": {
        "count": 5164,
        "mean_abs_error_m": 0.0422,
        "rmse_m": 0.0512,
        "estimated_thickness_m": 0.1914
      }
    },
    {
      "id": "W_Level_00_10",
      "name": "Exterior Wall 10",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 4.164,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        10.118,
        1.91
      ],
      "p2": [
        8.139,
        -1.754
      ],
      "start": [
        10.118,
        1.91
      ],
      "end": [
        8.139,
        -1.754
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          10.051256383442421,
          1.9457722063232645
        ],
        [
          8.042391858479453,
          -1.7724749810038558
        ],
        [
          8.235539038672501,
          -1.7347500981879431
        ],
        [
          10.184986797981463,
          1.8735214192879925
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.392,
      "double_sided": false,
      "residuals": {
        "count": 7426,
        "mean_abs_error_m": 0.0364,
        "rmse_m": 0.0505,
        "estimated_thickness_m": 0.1253
      }
    },
    {
      "id": "W_Level_00_11",
      "name": "Interior Wall 11",
      "type": "Interior",
      "thickness": 0.126,
      "length": 3.731,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        13.671,
        -3.636
      ],
      "p2": [
        10.388,
        -1.862
      ],
      "start": [
        13.671,
        -3.636
      ],
      "end": [
        10.388,
        -1.862
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_11_1",
          "name": "Detected Door W_Level_00_11_1",
          "type": "Door",
          "offset": 3.25,
          "width": 0.7,
          "height": 2.177,
          "sill_z": -0.031
        }
      ],
      "mitred_polygon": [
        [
          13.767541333688015,
          -3.6163182020604596
        ],
        [
          10.4711906867736,
          -1.8353925285348924
        ],
        [
          10.304842138578412,
          -1.8887325745918087
        ],
        [
          13.573918819369736,
          -3.654922890235183
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.503,
      "double_sided": true,
      "residuals": {
        "count": 10047,
        "mean_abs_error_m": 0.0278,
        "rmse_m": 0.0503,
        "estimated_thickness_m": 0.13
      }
    },
    {
      "id": "W_Level_00_12",
      "name": "Exterior Wall 12",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 3.603,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        14.513,
        -2.077
      ],
      "p2": [
        12.8,
        -5.247
      ],
      "start": [
        14.513,
        -2.077
      ],
      "end": [
        12.8,
        -5.247
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          14.409557175249839,
          -2.1082232856756677
        ],
        [
          12.762720826487195,
          -5.156385342242251
        ],
        [
          12.83750980949746,
          -5.3377319937699
        ],
        [
          14.615538376824153,
          -2.0467436581718985
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.552,
      "double_sided": false,
      "residuals": {
        "count": 5583,
        "mean_abs_error_m": 0.0259,
        "rmse_m": 0.0457,
        "estimated_thickness_m": 0.1761
      }
    },
    {
      "id": "W_Level_00_14",
      "name": "Exterior Wall 14",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 2.987,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        10.818,
        -5.557
      ],
      "p2": [
        8.19,
        -4.137
      ],
      "start": [
        10.818,
        -5.557
      ],
      "end": [
        8.19,
        -4.137
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "WIN_W_Level_00_14_1",
          "name": "Detected Window W_Level_00_14_1",
          "type": "Window",
          "offset": 0.45,
          "width": 0.9,
          "height": 1.567,
          "sill_z": 0.837
        }
      ],
      "mitred_polygon": [
        [
          10.853875396946748,
          -5.489744236482232
        ],
        [
          8.225772855126758,
          -4.069854245784121
        ],
        [
          8.153522068091485,
          -4.203584660323163
        ],
        [
          10.781624609911475,
          -5.623474651021273
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.31,
      "double_sided": false,
      "residuals": {
        "count": 6515,
        "mean_abs_error_m": 0.0396,
        "rmse_m": 0.0529,
        "estimated_thickness_m": 0.1486
      }
    },
    {
      "id": "W_Level_00_15",
      "name": "Exterior Wall 15",
      "type": "Exterior",
      "thickness": 0.152,
      "length": 2.492,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        10.512,
        -4.011
      ],
      "p2": [
        9.327,
        -6.203
      ],
      "start": [
        10.512,
        -4.011
      ],
      "end": [
        9.327,
        -6.203
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_15_1",
          "name": "Detected Door W_Level_00_15_1",
          "type": "Door",
          "offset": 0.65,
          "width": 0.7,
          "height": 2.162,
          "sill_z": -0.031
        }
      ],
      "mitred_polygon": [
        [
          10.474186262595419,
          -3.919954392943634
        ],
        [
          9.26003559962872,
          -6.1672499330201855
        ],
        [
          9.393766014167761,
          -6.239500720055458
        ],
        [
          10.548975245605684,
          -4.101301044471283
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.432,
      "double_sided": false,
      "residuals": {
        "count": 4584,
        "mean_abs_error_m": 0.0401,
        "rmse_m": 0.0568,
        "estimated_thickness_m": 0.1289
      }
    },
    {
      "id": "W_Level_00_16",
      "name": "Interior Wall 16",
      "type": "Interior",
      "thickness": 0.121,
      "length": 2.424,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        9.925,
        -2.719
      ],
      "p2": [
        11.077,
        -0.586
      ],
      "start": [
        9.925,
        -2.719
      ],
      "end": [
        11.077,
        -0.586
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          9.948733946586911,
          -2.802418069859068
        ],
        [
          11.166603159305895,
          -0.5482397923029296
        ],
        [
          10.987895923854675,
          -0.6244547776888921
        ],
        [
          9.90169426382497,
          -2.6349269708548047
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.56,
      "double_sided": true,
      "residuals": {
        "count": 7032,
        "mean_abs_error_m": 0.0192,
        "rmse_m": 0.039,
        "estimated_thickness_m": 0.1252
      }
    },
    {
      "id": "W_Level_00_17",
      "name": "Interior Wall 17",
      "type": "Interior",
      "thickness": 0.124,
      "length": 2.601,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        12.8,
        -5.247
      ],
      "p2": [
        10.512,
        -4.011
      ],
      "start": [
        12.8,
        -5.247
      ],
      "end": [
        10.512,
        -4.011
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          12.762720826487195,
          -5.156385342242251
        ],
        [
          10.474186262595419,
          -3.9199543929436342
        ],
        [
          10.548975245605684,
          -4.101301044471283
        ],
        [
          12.83750980949746,
          -5.3377319937699
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.47,
      "double_sided": true,
      "residuals": {
        "count": 6851,
        "mean_abs_error_m": 0.0317,
        "rmse_m": 0.0541,
        "estimated_thickness_m": 0.1295
      }
    },
    {
      "id": "W_Level_00_18",
      "name": "Interior Wall 18",
      "type": "Interior",
      "thickness": 0.125,
      "length": 2.005,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        9.903,
        -2.707
      ],
      "p2": [
        8.139,
        -1.754
      ],
      "start": [
        9.903,
        -2.707
      ],
      "end": [
        8.139,
        -1.754
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_18_1",
          "name": "Detected Door W_Level_00_18_1",
          "type": "Door",
          "offset": 0.75,
          "width": 0.7,
          "height": 2.162,
          "sill_z": -0.031
        }
      ],
      "mitred_polygon": [
        [
          9.90169426382497,
          -2.6349269708548047
        ],
        [
          8.206219802043567,
          -1.7189097380947242
        ],
        [
          8.14680303638956,
          -1.8288854079459091
        ],
        [
          9.948733946586911,
          -2.802418069859068
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.442,
      "double_sided": true,
      "residuals": {
        "count": 4775,
        "mean_abs_error_m": 0.0335,
        "rmse_m": 0.0517,
        "estimated_thickness_m": 0.1338
      }
    },
    {
      "id": "W_Level_00_19",
      "name": "Interior Wall 19",
      "type": "Interior",
      "thickness": 0.124,
      "length": 1.786,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        10.668,
        -4.043
      ],
      "p2": [
        11.517,
        -2.472
      ],
      "start": [
        10.668,
        -4.043
      ],
      "end": [
        11.517,
        -2.472
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_19_1",
          "name": "Detected Door W_Level_00_19_1",
          "type": "Door",
          "offset": 1.1,
          "width": 0.8,
          "height": 2.169,
          "sill_z": -0.031
        }
      ],
      "mitred_polygon": [
        [
          10.73046359410119,
          -4.058413837374547
        ],
        [
          11.54166158698373,
          -2.5569513853674795
        ],
        [
          11.492457822270596,
          -2.3871544786287098
        ],
        [
          10.562426298080041,
          -4.10856827033815
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.324,
      "double_sided": true,
      "residuals": {
        "count": 3719,
        "mean_abs_error_m": 0.0371,
        "rmse_m": 0.0572,
        "estimated_thickness_m": 0.1333
      }
    },
    {
      "id": "W_Level_00_20",
      "name": "Interior Wall 20",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.499,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        -1.059,
        -2.177
      ],
      "p2": [
        -2.378,
        -1.464
      ],
      "start": [
        -1.059,
        -2.177
      ],
      "end": [
        -2.378,
        -1.464
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          -1.0894103899887675,
          -2.073535244347601
        ],
        [
          -2.3416305365567776,
          -1.3969958688972262
        ],
        [
          -2.4138813235920495,
          -1.5307262834362674
        ],
        [
          -1.0279307624849987,
          -2.279516445921914
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.746,
      "double_sided": false,
      "residuals": {
        "count": 2648,
        "mean_abs_error_m": 0.0187,
        "rmse_m": 0.0335,
        "estimated_thickness_m": 0.1842
      }
    },
    {
      "id": "W_Level_00_21",
      "name": "Interior Wall 21",
      "type": "Interior",
      "thickness": 0.152,
      "length": 10.03,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        2.097,
        5.713
      ],
      "p2": [
        -2.67,
        -3.112
      ],
      "start": [
        2.097,
        5.713
      ],
      "end": [
        -2.67,
        -3.112
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_21_M1",
          "name": "Merged Door W_Level_00_21_1",
          "type": "Door",
          "offset": 7.554,
          "width": 1.773,
          "height": 2.134,
          "sill_z": -0.031
        },
        {
          "id": "OP_W_Level_00_21_M2",
          "name": "Merged Door W_Level_00_21_2",
          "type": "Door",
          "offset": 4.998,
          "width": 1.845,
          "height": 2.134,
          "sill_z": -0.031
        },
        {
          "id": "OP_W_Level_00_21_M3",
          "name": "Merged Door W_Level_00_21_3",
          "type": "Door",
          "offset": 2.482,
          "width": 1.85,
          "height": 2.134,
          "sill_z": -0.031
        }
      ],
      "mitred_polygon": [
        [
          2.030179291392563,
          5.748645973587265
        ],
        [
          -2.737337108011457,
          -3.07564467535368
        ],
        [
          -2.6036066934724156,
          -3.147895462388952
        ],
        [
          2.163909705931604,
          5.676395186551992
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.816,
      "double_sided": false,
      "residuals": {
        "count": 13415,
        "mean_abs_error_m": 0.0434,
        "rmse_m": 0.0559,
        "estimated_thickness_m": 0.1921
      }
    },
    {
      "id": "W_Level_00_23",
      "name": "Interior Wall 23",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.635,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        12.544,
        -5.109
      ],
      "p2": [
        11.766,
        -6.547
      ],
      "start": [
        12.544,
        -5.109
      ],
      "end": [
        11.766,
        -6.547
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          12.447370182230836,
          -5.1269505105835735
        ],
        [
          11.735587456222545,
          -6.444403273615043
        ],
        [
          11.797067083726313,
          -6.650384475189357
        ],
        [
          12.640042028298653,
          -5.090105433126469
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.556,
      "double_sided": false,
      "residuals": {
        "count": 2624,
        "mean_abs_error_m": 0.0244,
        "rmse_m": 0.0458,
        "estimated_thickness_m": 0.1946
      }
    },
    {
      "id": "W_Level_00_24",
      "name": "Interior Wall 24",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.432,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        10.096,
        -2.403
      ],
      "p2": [
        8.849,
        -3.108
      ],
      "start": [
        10.096,
        -2.403
      ],
      "end": [
        8.849,
        -3.108
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          10.064413276597003,
          -2.333747123211563
        ],
        [
          9.092008815157554,
          -2.883686373787463
        ],
        [
          9.152997760002407,
          -3.023818588015908
        ],
        [
          10.126600253227952,
          -2.4732017956055783
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.429,
      "double_sided": false,
      "residuals": {
        "count": 3901,
        "mean_abs_error_m": 0.0464,
        "rmse_m": 0.0593,
        "estimated_thickness_m": 0.1513
      }
    },
    {
      "id": "W_Level_00_25",
      "name": "Interior Wall 25",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.227,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        1.202,
        2.324
      ],
      "p2": [
        0.122,
        2.907
      ],
      "start": [
        1.202,
        2.324
      ],
      "end": [
        0.122,
        2.907
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          1.304621489324898,
          2.3544410841270524
        ],
        [
          0.15852148951668163,
          2.973646724763831
        ],
        [
          0.08627070248140947,
          2.83991631022479
        ],
        [
          1.0986402877505848,
          2.292961456623283
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.741,
      "double_sided": false,
      "residuals": {
        "count": 2541,
        "mean_abs_error_m": 0.0208,
        "rmse_m": 0.0345,
        "estimated_thickness_m": 0.1972
      }
    },
    {
      "id": "W_Level_00_26",
      "name": "Interior Wall 26",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.3,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        0.97,
        4.551
      ],
      "p2": [
        2.114,
        3.933
      ],
      "start": [
        0.97,
        4.551
      ],
      "end": [
        2.114,
        3.933
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          0.9341325136624995,
          4.484461348465768
        ],
        [
          2.0778333479189617,
          3.866551909593858
        ],
        [
          2.1500841349542337,
          4.000282324132899
        ],
        [
          1.0063833006977716,
          4.618191763004809
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.741,
      "double_sided": false,
      "residuals": {
        "count": 2532,
        "mean_abs_error_m": 0.0196,
        "rmse_m": 0.0356,
        "estimated_thickness_m": 0.1903
      }
    },
    {
      "id": "W_Level_00_27",
      "name": "Interior Wall 27",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.288,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        0.589,
        1.191
      ],
      "p2": [
        1.202,
        2.324
      ],
      "start": [
        0.589,
        1.191
      ],
      "end": [
        1.202,
        2.324
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          0.6562611406858581,
          1.1543780571063615
        ],
        [
          1.304621489324898,
          2.3544410841270524
        ],
        [
          1.0986402877505848,
          2.292961456623283
        ],
        [
          0.5225307261468171,
          1.2266288441416335
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.463,
      "double_sided": false,
      "residuals": {
        "count": 3266,
        "mean_abs_error_m": 0.0804,
        "rmse_m": 0.0967,
        "estimated_thickness_m": 0.2849
      }
    },
    {
      "id": "W_Level_00_28",
      "name": "Interior Wall 28",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.063,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        9.903,
        -2.707
      ],
      "p2": [
        8.89,
        -3.027
      ],
      "start": [
        9.903,
        -2.707
      ],
      "end": [
        8.89,
        -3.027
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          9.906453202544363,
          -2.6261185568039025
        ],
        [
          9.092008815157554,
          -2.883686373787463
        ],
        [
          8.45252839088224,
          -3.245341836333717
        ],
        [
          9.968445567573706,
          -2.7659334396706985
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.3,
      "double_sided": false,
      "residuals": {
        "count": 2749,
        "mean_abs_error_m": 0.0418,
        "rmse_m": 0.0533,
        "estimated_thickness_m": 0.1691
      }
    },
    {
      "id": "W_Level_00_29",
      "name": "Interior Wall 29",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.023,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        9.471,
        -4.035
      ],
      "p2": [
        10.495,
        -4.042
      ],
      "start": [
        9.471,
        -4.035
      ],
      "end": [
        10.495,
        -4.042
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          9.884543720455781,
          -4.113453821596937
        ],
        [
          10.367779136039124,
          -4.116905453661278
        ],
        [
          10.621688204712582,
          -3.9667151864794734
        ],
        [
          9.26024638450035,
          -3.956990741439148
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.5,
      "double_sided": false,
      "residuals": {
        "count": 2499,
        "mean_abs_error_m": 0.0405,
        "rmse_m": 0.0519,
        "estimated_thickness_m": 0.164
      }
    },
    {
      "id": "W_Level_00_30",
      "name": "Interior Wall 30",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.534,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        0.504,
        -0.387
      ],
      "p2": [
        -0.657,
        0.616
      ],
      "start": [
        0.504,
        -0.387
      ],
      "end": [
        -0.657,
        0.616
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          0.7819915549190867,
          -0.5264830498318133
        ],
        [
          -0.560803896012912,
          0.6331687465366308
        ],
        [
          -0.7525910642263524,
          0.5979611368643619
        ],
        [
          0.6951738905182179,
          -0.6523433896542064
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.378,
      "double_sided": false,
      "residuals": {
        "count": 2527,
        "mean_abs_error_m": 0.0455,
        "rmse_m": 0.0584,
        "estimated_thickness_m": 0.1221
      }
    },
    {
      "id": "W_Level_00_31",
      "name": "Interior Wall 31",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.007,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        14.499,
        -7.843
      ],
      "p2": [
        13.613,
        -7.365
      ],
      "start": [
        14.499,
        -7.843
      ],
      "end": [
        13.613,
        -7.365
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          14.535226602262432,
          -7.776454184845311
        ],
        [
          13.649413943805044,
          -7.297874484333961
        ],
        [
          13.577163156769771,
          -7.431604898873002
        ],
        [
          14.462975815227159,
          -7.910184599384352
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.478,
      "double_sided": false,
      "residuals": {
        "count": 383,
        "mean_abs_error_m": 0.0225,
        "rmse_m": 0.0393,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_32",
      "name": "Interior Wall 32",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.007,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        3.891,
        8.871
      ],
      "p2": [
        4.776,
        8.392
      ],
      "start": [
        3.891,
        8.871
      ],
      "end": [
        4.776,
        8.392
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          3.8544982407404187,
          8.803710557045784
        ],
        [
          4.740162960190742,
          8.32521078382495
        ],
        [
          4.812413747226015,
          8.458941198363991
        ],
        [
          3.9267490277756907,
          8.937440971584826
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.933,
      "double_sided": false,
      "residuals": {
        "count": 1583,
        "mean_abs_error_m": 0.0057,
        "rmse_m": 0.0107,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_33",
      "name": "Interior Wall 33",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.823,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        0.16,
        2.127
      ],
      "p2": [
        0.884,
        1.735
      ],
      "start": [
        0.16,
        2.127
      ],
      "end": [
        0.884,
        1.735
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          0.1903871468785303,
          2.023563144798962
        ],
        [
          0.914494908247256,
          1.6323480585556895
        ],
        [
          0.9867456952825282,
          1.7660784730947308
        ],
        [
          0.12890751937476114,
          2.2295443463732756
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.933,
      "double_sided": false,
      "residuals": {
        "count": 1587,
        "mean_abs_error_m": 0.012,
        "rmse_m": 0.0216,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_34",
      "name": "Interior Wall 34",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.938,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        2.588,
        6.623
      ],
      "p2": [
        3.413,
        6.177
      ],
      "start": [
        2.588,
        6.623
      ],
      "end": [
        3.413,
        6.177
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          2.5519247426722225,
          6.55611079972789
        ],
        [
          3.310367332482724,
          6.146345570002373
        ],
        [
          3.5163485340570375,
          6.207825197506141
        ],
        [
          2.6241755297074945,
          6.689841214266931
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.944,
      "double_sided": false,
      "residuals": {
        "count": 1702,
        "mean_abs_error_m": 0.0099,
        "rmse_m": 0.0123,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_35",
      "name": "Interior Wall 35",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.974,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        -0.55,
        -1.234
      ],
      "p2": [
        -1.406,
        -0.772
      ],
      "start": [
        -0.55,
        -1.234
      ],
      "end": [
        -1.406,
        -0.772
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          -0.4467168054006949,
          -1.20373600661936
        ],
        [
          -1.3032231126558702,
          -0.7409897045670704
        ],
        [
          -1.5092043142301843,
          -0.8024693320708387
        ],
        [
          -0.652698006975008,
          -1.2652156341231293
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.644,
      "double_sided": false,
      "residuals": {
        "count": 1374,
        "mean_abs_error_m": 0.0268,
        "rmse_m": 0.0436,
        "estimated_thickness_m": 0.2061
      }
    },
    {
      "id": "W_Level_00_36",
      "name": "Interior Wall 36",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.93,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        15.101,
        -5.14
      ],
      "p2": [
        14.659,
        -5.959
      ],
      "start": [
        15.101,
        -5.14
      ],
      "end": [
        14.659,
        -5.959
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          15.034634485653186,
          -5.1039107854261605
        ],
        [
          14.592430201132412,
          -5.922395465060632
        ],
        [
          14.726160615671454,
          -5.9946462520959045
        ],
        [
          15.168364900192227,
          -5.176161572461433
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.778,
      "double_sided": false,
      "residuals": {
        "count": 1177,
        "mean_abs_error_m": 0.0138,
        "rmse_m": 0.019,
        "estimated_thickness_m": 0.0885
      }
    },
    {
      "id": "W_Level_00_37",
      "name": "Interior Wall 37",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.895,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        14.292,
        -4.753
      ],
      "p2": [
        13.867,
        -5.54
      ],
      "start": [
        14.292,
        -4.753
      ],
      "end": [
        13.867,
        -5.54
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          14.225311589942454,
          -4.716721893480742
        ],
        [
          13.799861526398578,
          -5.5041958532537745
        ],
        [
          13.93359194093762,
          -5.576446640289047
        ],
        [
          14.359042004481495,
          -4.788972680516014
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.422,
      "double_sided": false,
      "residuals": {
        "count": 468,
        "mean_abs_error_m": 0.0134,
        "rmse_m": 0.0201,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_38",
      "name": "Interior Wall 38",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.596,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        6.911,
        -4.767
      ],
      "p2": [
        6.387,
        -4.484
      ],
      "start": [
        6.911,
        -4.767
      ],
      "end": [
        6.387,
        -4.484
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          6.9471785501997925,
          -4.700605315988974
        ],
        [
          6.674799240622279,
          -4.553446425044579
        ],
        [
          6.099299788347983,
          -4.4152857199508855
        ],
        [
          6.87492776316452,
          -4.834335730528015
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.583,
      "double_sided": false,
      "residuals": {
        "count": 200,
        "mean_abs_error_m": 0.0109,
        "rmse_m": 0.023,
        "estimated_thickness_m": 0.152
      }
    },
    {
      "id": "W_Level_00_39",
      "name": "Interior Wall 39",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.661,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        3.099,
        5.595
      ],
      "p2": [
        3.413,
        6.177
      ],
      "start": [
        3.099,
        5.595
      ],
      "end": [
        3.413,
        6.177
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          3.165934268904861,
          5.55923648502171
        ],
        [
          3.516348534057037,
          6.207825197506141
        ],
        [
          3.3103673324827234,
          6.146345570002373
        ],
        [
          3.03220385436582,
          5.631487272056983
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.653,
      "double_sided": false,
      "residuals": {
        "count": 1046,
        "mean_abs_error_m": 0.0413,
        "rmse_m": 0.0565,
        "estimated_thickness_m": 0.1834
      }
    },
    {
      "id": "W_Level_00_40",
      "name": "Interior Wall 40",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.585,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        7.499,
        -2.426
      ],
      "p2": [
        8.014,
        -2.704
      ],
      "start": [
        7.499,
        -2.426
      ],
      "end": [
        8.014,
        -2.704
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          7.211320514237387,
          -2.3570245057637527
        ],
        [
          7.977501998973368,
          -2.770970843063612
        ],
        [
          8.049752786008641,
          -2.6372404285245707
        ],
        [
          7.786819966511683,
          -2.4951852108574455
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.667,
      "double_sided": false,
      "residuals": {
        "count": 1422,
        "mean_abs_error_m": 0.0229,
        "rmse_m": 0.0402,
        "estimated_thickness_m": 0.1246
      }
    },
    {
      "id": "W_Level_00_42",
      "name": "Interior Wall 42",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.771,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        10.74,
        -2.052
      ],
      "p2": [
        11.582,
        -0.494
      ],
      "start": [
        10.74,
        -2.052
      ],
      "end": [
        11.582,
        -0.494
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_42_C1",
          "name": "Corner Door W_Level_00_42_1",
          "type": "Door",
          "offset": 0.484,
          "width": 0.909,
          "height": 2.156,
          "sill_z": -0.031
        }
      ],
      "mitred_polygon": [
        [
          10.837149478038942,
          -2.0331097851704705
        ],
        [
          11.685146521175083,
          -0.46353524128191076
        ],
        [
          11.479165319600769,
          -0.5250148687856802
        ],
        [
          10.64352696372066,
          -2.0717144733451938
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.333,
      "double_sided": false,
      "residuals": {
        "count": 2374,
        "mean_abs_error_m": 0.0522,
        "rmse_m": 0.0666,
        "estimated_thickness_m": 0.1919
      }
    },
    {
      "id": "W_Level_00_43",
      "name": "Interior Wall 43",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.43,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        0.558,
        -0.046
      ],
      "p2": [
        -0.83,
        0.294
      ],
      "start": [
        0.558,
        -0.046
      ],
      "end": [
        -0.83,
        0.294
      ],
      "base_elevation": -0.031,
      "openings": [
        {
          "id": "OP_W_Level_00_43_C1",
          "name": "Corner Door W_Level_00_43_1",
          "type": "Door",
          "offset": 1.057,
          "width": 0.686,
          "height": 2.155,
          "sill_z": -0.031
        }
      ],
      "mitred_polygon": [
        [
          0.4672624441862523,
          0.05399880699963486
        ],
        [
          -0.71684003211611,
          0.34435836784879736
        ],
        [
          -0.9440574230421642,
          0.24357225633605295
        ],
        [
          0.5277123359169841,
          -0.11732760616312282
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.333,
      "double_sided": false,
      "residuals": {
        "count": 1775,
        "mean_abs_error_m": 0.0707,
        "rmse_m": 0.0841,
        "estimated_thickness_m": 0.2593
      }
    },
    {
      "id": "W_Level_00_44",
      "name": "Interior Wall 44",
      "type": "Interior",
      "thickness": 0.152,
      "length": 1.071,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        -1.059,
        -2.177
      ],
      "p2": [
        -0.55,
        -1.234
      ],
      "start": [
        -1.059,
        -2.177
      ],
      "end": [
        -0.55,
        -1.234
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          -1.0279307624849987,
          -2.279516445921914
        ],
        [
          -0.4467168054006949,
          -1.20373600661936
        ],
        [
          -0.6526980069750081,
          -1.2652156341231293
        ],
        [
          -1.0894103899887675,
          -2.073535244347601
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.361,
      "double_sided": false,
      "residuals": {
        "count": 1119,
        "mean_abs_error_m": 0.05,
        "rmse_m": 0.0656,
        "estimated_thickness_m": 0.1777
      }
    },
    {
      "id": "W_Level_00_45",
      "name": "Interior Wall 45",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.86,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        9.591,
        -3.962
      ],
      "p2": [
        10.425,
        -4.171
      ],
      "start": [
        9.591,
        -3.962
      ],
      "end": [
        10.425,
        -4.171
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          9.884543720455781,
          -4.113453821596937
        ],
        [
          10.31179257940609,
          -4.22053208161059
        ],
        [
          10.538519402295872,
          -4.120653972204705
        ],
        [
          9.903835326872013,
          -3.961587739420067
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.472,
      "double_sided": false,
      "residuals": {
        "count": 2140,
        "mean_abs_error_m": 0.0463,
        "rmse_m": 0.0585,
        "estimated_thickness_m": 0.1447
      }
    },
    {
      "id": "W_Level_00_46",
      "name": "Interior Wall 46",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.649,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        11.168,
        -4.654
      ],
      "p2": [
        11.738,
        -4.963
      ],
      "start": [
        11.168,
        -4.654
      ],
      "end": [
        11.738,
        -4.963
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          11.13144221794092,
          -4.721207844537731
        ],
        [
          11.70209155640253,
          -5.0295136549034964
        ],
        [
          11.774342343437803,
          -4.895783240364455
        ],
        [
          11.203693004976193,
          -4.58747742999869
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.426,
      "double_sided": false,
      "residuals": {
        "count": 1347,
        "mean_abs_error_m": 0.0577,
        "rmse_m": 0.0738,
        "estimated_thickness_m": 0.2474
      }
    },
    {
      "id": "W_Level_00_47",
      "name": "Interior Wall 47",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.788,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        7.176,
        6.726
      ],
      "p2": [
        6.801,
        6.033
      ],
      "start": [
        7.176,
        6.726
      ],
      "end": [
        6.801,
        6.033
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          7.145118308334073,
          6.829211683135491
        ],
        [
          6.734217874537797,
          6.068667921598033
        ],
        [
          6.867948289076838,
          5.99641713456276
        ],
        [
          7.206597935837841,
          6.623230481561177
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.5,
      "double_sided": false,
      "residuals": {
        "count": 1005,
        "mean_abs_error_m": 0.0555,
        "rmse_m": 0.0706,
        "estimated_thickness_m": 0.1977
      }
    },
    {
      "id": "W_Level_00_48",
      "name": "Interior Wall 48",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.593,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        16.271,
        -3.273
      ],
      "p2": [
        15.99,
        -3.795
      ],
      "start": [
        16.271,
        -3.273
      ],
      "end": [
        15.99,
        -3.795
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          16.20462641707432,
          -3.236707460662842
        ],
        [
          15.92275139764302,
          -3.758435524031133
        ],
        [
          16.05648181218206,
          -3.830686311066406
        ],
        [
          16.338356831613357,
          -3.308958247698115
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.759,
      "double_sided": false,
      "residuals": {
        "count": 593,
        "mean_abs_error_m": 0.0221,
        "rmse_m": 0.0403,
        "estimated_thickness_m": 0.2889
      }
    },
    {
      "id": "W_Level_00_50",
      "name": "Interior Wall 50",
      "type": "Interior",
      "thickness": 0.152,
      "length": 0.567,
      "base_z": -0.031,
      "height": 3.912,
      "p1": [
        15.431,
        -2.816
      ],
      "p2": [
        15.274,
        -3.361
      ],
      "start": [
        15.431,
        -2.816
      ],
      "end": [
        15.274,
        -3.361
      ],
      "base_elevation": -0.031,
      "openings": [],
      "mitred_polygon": [
        [
          15.35747264197737,
          -2.795060702644316
        ],
        [
          15.201248150789377,
          -3.339651389689789
        ],
        [
          15.34735526271408,
          -3.3815645361360076
        ],
        [
          15.503579753902073,
          -2.8369738490905347
        ]
      ],
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "surface_support": 0.63,
      "double_sided": false,
      "residuals": {
        "count": 858,
        "mean_abs_error_m": 0.0317,
        "rmse_m": 0.0419,
        "estimated_thickness_m": 0.2143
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
        2.58,
        7.02
      ],
      "width": 0.245,
      "depth": 0.375,
      "radius": 0.155,
      "base_z": -0.031,
      "height": 3.912,
      "rotation_deg": 61.62,
      "point_count": 1158
    },
    {
      "id": "COL_Level_00_02",
      "name": "Structural Column 02",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "shape": "rectangular",
      "center": [
        3.675,
        9.16
      ],
      "width": 0.198,
      "depth": 0.478,
      "radius": 0.169,
      "base_z": -0.031,
      "height": 3.912,
      "rotation_deg": 61.62,
      "point_count": 831
    }
  ],
  "beams": [
    {
      "id": "BEAM_Level_00_01",
      "name": "Structural Beam 01",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "start": [
        3.531,
        8.779,
        4.228
      ],
      "end": [
        2.876,
        7.567,
        4.228
      ],
      "width": 0.371,
      "depth": 0.251,
      "length": 1.378,
      "top_z": 4.228,
      "bottom_z": 3.977,
      "justification": "top",
      "point_count": 340
    },
    {
      "id": "BEAM_Level_00_02",
      "name": "Structural Beam 02",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "start": [
        4.877,
        2.421,
        3.777
      ],
      "end": [
        3.005,
        -1.044,
        3.777
      ],
      "width": 0.24,
      "depth": 0.239,
      "length": 3.938,
      "top_z": 3.777,
      "bottom_z": 3.538,
      "justification": "top",
      "point_count": 1023
    },
    {
      "id": "BEAM_Level_00_03",
      "name": "Structural Beam 03",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "start": [
        14.034,
        -2.389,
        3.663
      ],
      "end": [
        12.648,
        -1.64,
        3.663
      ],
      "width": 0.092,
      "depth": 0.4,
      "length": 1.576,
      "top_z": 3.663,
      "bottom_z": 3.263,
      "justification": "top",
      "point_count": 334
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
      "base_z": 0.141,
      "height": 0.871,
      "area_m2": 3.145,
      "polygon": [
        [
          8.01,
          0.798
        ],
        [
          7.139,
          1.272
        ],
        [
          7.138,
          1.27
        ],
        [
          7.098,
          1.205
        ],
        [
          6.777,
          0.674
        ],
        [
          6.721,
          0.575
        ],
        [
          6.195,
          -0.345
        ],
        [
          5.679,
          -1.272
        ],
        [
          5.668,
          -1.324
        ],
        [
          5.669,
          -1.326
        ],
        [
          5.689,
          -1.362
        ],
        [
          5.861,
          -1.651
        ],
        [
          5.915,
          -1.681
        ],
        [
          6.142,
          -1.805
        ],
        [
          6.173,
          -1.808
        ],
        [
          6.186,
          -1.806
        ],
        [
          6.195,
          -1.798
        ],
        [
          8.016,
          0.339
        ],
        [
          8.038,
          0.366
        ],
        [
          8.061,
          0.397
        ],
        [
          8.077,
          0.44
        ],
        [
          8.103,
          0.518
        ],
        [
          8.099,
          0.577
        ],
        [
          8.097,
          0.601
        ],
        [
          8.063,
          0.713
        ]
      ],
      "point_count": 2432
    },
    {
      "id": "CUST_Level_00_02",
      "name": "AsBuilt Casework 02",
      "category": "Casework",
      "revit_category": "OST_Casework",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.135,
      "height": 1.175,
      "area_m2": 1.19,
      "polygon": [
        [
          1.77,
          2.208
        ],
        [
          1.351,
          2.095
        ],
        [
          1.341,
          2.081
        ],
        [
          1.314,
          2.033
        ],
        [
          1.263,
          1.939
        ],
        [
          0.997,
          1.152
        ],
        [
          0.992,
          1.118
        ],
        [
          0.98,
          0.994
        ],
        [
          0.971,
          0.83
        ],
        [
          1.033,
          0.713
        ],
        [
          1.095,
          0.65
        ],
        [
          1.128,
          0.632
        ],
        [
          1.217,
          0.645
        ],
        [
          1.374,
          0.718
        ],
        [
          1.558,
          0.834
        ],
        [
          2.104,
          1.196
        ],
        [
          2.153,
          1.269
        ],
        [
          2.105,
          1.583
        ],
        [
          2.102,
          1.589
        ],
        [
          1.808,
          2.152
        ]
      ],
      "point_count": 1646
    },
    {
      "id": "CUST_Level_00_03",
      "name": "AsBuilt MechanicalEquipment 03",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.917,
      "height": 1.86,
      "area_m2": 1.51,
      "polygon": [
        [
          10.413,
          -7.393
        ],
        [
          10.707,
          -7.04
        ],
        [
          10.62,
          -6.832
        ],
        [
          9.926,
          -6.437
        ],
        [
          8.658,
          -5.894
        ],
        [
          8.611,
          -5.885
        ],
        [
          8.536,
          -5.885
        ],
        [
          8.403,
          -6.04
        ],
        [
          8.428,
          -6.115
        ],
        [
          8.45,
          -6.14
        ],
        [
          8.526,
          -6.223
        ],
        [
          9.076,
          -6.823
        ],
        [
          9.171,
          -6.882
        ],
        [
          9.613,
          -7.126
        ],
        [
          9.686,
          -7.165
        ],
        [
          10.223,
          -7.381
        ],
        [
          10.326,
          -7.419
        ]
      ],
      "point_count": 1462
    },
    {
      "id": "CUST_Level_00_04",
      "name": "AsBuilt Casework 04",
      "category": "Casework",
      "revit_category": "OST_Casework",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.168,
      "height": 1.06,
      "area_m2": 2.925,
      "polygon": [
        [
          -6.581,
          3.16
        ],
        [
          -6.576,
          3.077
        ],
        [
          -6.101,
          0.204
        ],
        [
          -5.285,
          1.29
        ],
        [
          -5.005,
          2.426
        ],
        [
          -4.999,
          2.462
        ],
        [
          -5.014,
          2.527
        ],
        [
          -5.105,
          2.644
        ],
        [
          -5.182,
          2.725
        ],
        [
          -5.377,
          2.889
        ],
        [
          -5.485,
          2.96
        ],
        [
          -5.577,
          3.016
        ],
        [
          -5.621,
          3.042
        ],
        [
          -5.71,
          3.094
        ],
        [
          -5.964,
          3.228
        ],
        [
          -6.145,
          3.304
        ],
        [
          -6.512,
          3.337
        ],
        [
          -6.554,
          3.334
        ],
        [
          -6.565,
          3.327
        ]
      ],
      "point_count": 1397
    },
    {
      "id": "CUST_Level_00_05",
      "name": "AsBuilt MechanicalEquipment 05",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 2.395,
      "height": 0.431,
      "area_m2": 2.466,
      "polygon": [
        [
          13.575,
          -3.277
        ],
        [
          13.675,
          -3.129
        ],
        [
          13.76,
          -2.974
        ],
        [
          13.973,
          -2.574
        ],
        [
          14.085,
          -2.362
        ],
        [
          14.179,
          -2.173
        ],
        [
          13.916,
          -2.027
        ],
        [
          13.726,
          -1.925
        ],
        [
          12.975,
          -1.527
        ],
        [
          12.759,
          -1.414
        ],
        [
          12.027,
          -1.866
        ],
        [
          11.876,
          -2.026
        ],
        [
          11.873,
          -2.076
        ],
        [
          11.874,
          -2.176
        ],
        [
          11.974,
          -2.324
        ],
        [
          12.124,
          -2.526
        ],
        [
          12.276,
          -2.627
        ],
        [
          13.475,
          -3.274
        ]
      ],
      "point_count": 1113
    },
    {
      "id": "CUST_Level_00_06",
      "name": "AsBuilt MechanicalEquipment 06",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 2.789,
      "height": 0.726,
      "area_m2": 0.758,
      "polygon": [
        [
          -1.211,
          0.847
        ],
        [
          -0.92,
          0.689
        ],
        [
          -0.911,
          0.689
        ],
        [
          -0.893,
          0.702
        ],
        [
          -0.641,
          1.143
        ],
        [
          -0.164,
          2.064
        ],
        [
          -0.121,
          2.18
        ],
        [
          -0.125,
          2.184
        ],
        [
          -0.148,
          2.202
        ],
        [
          -0.236,
          2.256
        ],
        [
          -0.444,
          2.352
        ],
        [
          -0.446,
          2.353
        ],
        [
          -0.456,
          2.351
        ],
        [
          -0.504,
          2.305
        ],
        [
          -0.558,
          2.223
        ],
        [
          -0.654,
          2.075
        ],
        [
          -0.853,
          1.74
        ],
        [
          -1.159,
          1.162
        ],
        [
          -1.226,
          1.025
        ],
        [
          -1.256,
          0.898
        ],
        [
          -1.253,
          0.89
        ]
      ],
      "point_count": 764
    },
    {
      "id": "CUST_Level_00_07",
      "name": "AsBuilt Columns 07",
      "category": "Columns",
      "revit_category": "OST_Columns",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.129,
      "height": 1.597,
      "area_m2": 0.564,
      "polygon": [
        [
          12.228,
          -4.226
        ],
        [
          11.372,
          -3.547
        ],
        [
          11.227,
          -3.512
        ],
        [
          11.185,
          -3.559
        ],
        [
          11.174,
          -3.575
        ],
        [
          11.129,
          -3.683
        ],
        [
          11.127,
          -3.817
        ],
        [
          11.13,
          -3.852
        ],
        [
          11.233,
          -4.064
        ],
        [
          11.272,
          -4.109
        ],
        [
          11.361,
          -4.201
        ],
        [
          11.443,
          -4.259
        ],
        [
          11.701,
          -4.401
        ],
        [
          11.994,
          -4.503
        ],
        [
          12.023,
          -4.512
        ],
        [
          12.114,
          -4.526
        ],
        [
          12.152,
          -4.464
        ],
        [
          12.211,
          -4.322
        ]
      ],
      "point_count": 515
    },
    {
      "id": "CUST_Level_00_08",
      "name": "AsBuilt MechanicalEquipment 08",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.575,
      "height": 0.961,
      "area_m2": 0.514,
      "polygon": [
        [
          -7.413,
          -1.736
        ],
        [
          -7.35,
          -1.791
        ],
        [
          -7.326,
          -1.806
        ],
        [
          -7.293,
          -1.809
        ],
        [
          -7.222,
          -1.778
        ],
        [
          -7.157,
          -1.682
        ],
        [
          -6.795,
          -1.059
        ],
        [
          -6.72,
          -0.927
        ],
        [
          -6.672,
          -0.838
        ],
        [
          -6.615,
          -0.729
        ],
        [
          -6.498,
          -0.501
        ],
        [
          -6.46,
          -0.427
        ],
        [
          -6.445,
          -0.381
        ],
        [
          -6.445,
          -0.338
        ],
        [
          -6.792,
          -0.41
        ],
        [
          -6.86,
          -0.436
        ],
        [
          -6.89,
          -0.465
        ],
        [
          -7.371,
          -1.428
        ],
        [
          -7.38,
          -1.47
        ],
        [
          -7.387,
          -1.518
        ],
        [
          -7.409,
          -1.69
        ]
      ],
      "point_count": 514
    },
    {
      "id": "CUST_Level_00_09",
      "name": "AsBuilt MechanicalEquipment 09",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 2.789,
      "height": 0.718,
      "area_m2": 0.587,
      "polygon": [
        [
          0.957,
          4.242
        ],
        [
          0.841,
          4.546
        ],
        [
          0.817,
          4.56
        ],
        [
          0.771,
          4.567
        ],
        [
          0.768,
          4.567
        ],
        [
          0.746,
          4.556
        ],
        [
          0.692,
          4.459
        ],
        [
          -0.003,
          3.204
        ],
        [
          -0.016,
          3.171
        ],
        [
          -0.021,
          3.129
        ],
        [
          -0.004,
          3.097
        ],
        [
          -0.0,
          3.091
        ],
        [
          0.023,
          3.078
        ],
        [
          0.027,
          3.077
        ],
        [
          0.057,
          3.072
        ],
        [
          0.336,
          3.07
        ],
        [
          0.374,
          3.075
        ],
        [
          0.529,
          3.325
        ],
        [
          0.876,
          4.022
        ],
        [
          0.937,
          4.164
        ]
      ],
      "point_count": 503
    },
    {
      "id": "CUST_Level_00_10",
      "name": "AsBuilt MechanicalEquipment 10",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 1.415,
      "height": 1.295,
      "area_m2": 0.598,
      "polygon": [
        [
          8.073,
          -2.404
        ],
        [
          8.062,
          -2.924
        ],
        [
          8.127,
          -2.973
        ],
        [
          8.224,
          -3.027
        ],
        [
          8.274,
          -3.026
        ],
        [
          8.883,
          -2.777
        ],
        [
          9.071,
          -2.687
        ],
        [
          9.081,
          -2.67
        ],
        [
          9.077,
          -2.626
        ],
        [
          8.874,
          -2.425
        ],
        [
          8.723,
          -2.325
        ],
        [
          8.638,
          -2.277
        ],
        [
          8.365,
          -2.139
        ],
        [
          8.327,
          -2.125
        ],
        [
          8.238,
          -2.096
        ],
        [
          8.156,
          -2.175
        ]
      ],
      "point_count": 427
    },
    {
      "id": "CUST_Level_00_11",
      "name": "AsBuilt Furniture 11",
      "category": "Furniture",
      "revit_category": "OST_Furniture",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.172,
      "height": 0.826,
      "area_m2": 0.281,
      "polygon": [
        [
          -4.545,
          0.545
        ],
        [
          -5.156,
          0.857
        ],
        [
          -5.167,
          0.854
        ],
        [
          -5.209,
          0.808
        ],
        [
          -5.253,
          0.718
        ],
        [
          -5.264,
          0.68
        ],
        [
          -5.279,
          0.586
        ],
        [
          -5.236,
          0.533
        ],
        [
          -4.801,
          0.112
        ],
        [
          -4.685,
          0.27
        ],
        [
          -4.657,
          0.314
        ],
        [
          -4.645,
          0.335
        ],
        [
          -4.606,
          0.415
        ]
      ],
      "point_count": 332
    },
    {
      "id": "CUST_Level_00_12",
      "name": "AsBuilt MechanicalEquipment 12",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 1.036,
      "height": 0.605,
      "area_m2": 0.324,
      "polygon": [
        [
          12.091,
          -4.609
        ],
        [
          12.465,
          -4.811
        ],
        [
          12.675,
          -4.923
        ],
        [
          12.726,
          -4.874
        ],
        [
          12.896,
          -4.567
        ],
        [
          12.905,
          -4.54
        ],
        [
          12.904,
          -4.498
        ],
        [
          12.856,
          -4.446
        ],
        [
          12.659,
          -4.35
        ],
        [
          12.407,
          -4.247
        ],
        [
          12.371,
          -4.237
        ],
        [
          12.278,
          -4.323
        ],
        [
          12.199,
          -4.432
        ],
        [
          12.141,
          -4.519
        ]
      ],
      "point_count": 330
    },
    {
      "id": "CUST_Level_00_13",
      "name": "AsBuilt MechanicalEquipment 13",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.44,
      "height": 0.343,
      "area_m2": 0.478,
      "polygon": [
        [
          6.871,
          -0.224
        ],
        [
          6.624,
          -0.726
        ],
        [
          6.627,
          -0.876
        ],
        [
          6.677,
          -0.925
        ],
        [
          7.119,
          -0.904
        ],
        [
          7.157,
          -0.902
        ],
        [
          7.172,
          -0.901
        ],
        [
          7.271,
          -0.861
        ],
        [
          7.322,
          -0.822
        ],
        [
          7.416,
          -0.616
        ],
        [
          7.423,
          -0.594
        ],
        [
          7.416,
          -0.486
        ],
        [
          7.198,
          -0.052
        ],
        [
          7.126,
          -0.075
        ]
      ],
      "point_count": 310
    },
    {
      "id": "CUST_Level_00_14",
      "name": "AsBuilt MechanicalEquipment 14",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.72,
      "height": 1.1,
      "area_m2": 0.234,
      "polygon": [
        [
          11.213,
          -7.425
        ],
        [
          10.595,
          -7.419
        ],
        [
          10.592,
          -7.426
        ],
        [
          10.539,
          -7.584
        ],
        [
          10.682,
          -7.826
        ],
        [
          10.7,
          -7.842
        ],
        [
          10.844,
          -7.961
        ],
        [
          10.893,
          -7.957
        ],
        [
          10.907,
          -7.954
        ],
        [
          10.93,
          -7.93
        ],
        [
          11.025,
          -7.778
        ],
        [
          11.111,
          -7.623
        ],
        [
          11.2,
          -7.452
        ]
      ],
      "point_count": 304
    },
    {
      "id": "CUST_Level_00_15",
      "name": "AsBuilt SanitaryTerminal 15",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.235,
      "height": 0.984,
      "area_m2": 0.343,
      "polygon": [
        [
          13.779,
          -2.871
        ],
        [
          14.084,
          -2.374
        ],
        [
          13.901,
          -2.292
        ],
        [
          13.533,
          -2.187
        ],
        [
          13.525,
          -2.185
        ],
        [
          13.507,
          -2.187
        ],
        [
          13.491,
          -2.197
        ],
        [
          13.478,
          -2.208
        ],
        [
          13.447,
          -2.245
        ],
        [
          13.405,
          -2.3
        ],
        [
          13.394,
          -2.322
        ],
        [
          13.341,
          -2.43
        ],
        [
          13.315,
          -2.489
        ],
        [
          13.307,
          -2.532
        ],
        [
          13.312,
          -2.565
        ],
        [
          13.541,
          -2.826
        ],
        [
          13.661,
          -2.887
        ],
        [
          13.748,
          -2.91
        ]
      ],
      "point_count": 273
    },
    {
      "id": "CUST_Level_00_16",
      "name": "AsBuilt MechanicalEquipment 16",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.37,
      "height": 0.399,
      "area_m2": 0.253,
      "polygon": [
        [
          5.495,
          1.486
        ],
        [
          5.617,
          1.587
        ],
        [
          5.714,
          1.794
        ],
        [
          5.718,
          1.832
        ],
        [
          5.7,
          1.915
        ],
        [
          5.612,
          2.008
        ],
        [
          5.563,
          2.051
        ],
        [
          5.416,
          2.095
        ],
        [
          5.382,
          2.084
        ],
        [
          5.338,
          2.069
        ],
        [
          5.223,
          1.946
        ],
        [
          5.141,
          1.802
        ],
        [
          5.125,
          1.773
        ],
        [
          5.141,
          1.678
        ],
        [
          5.232,
          1.587
        ],
        [
          5.284,
          1.542
        ],
        [
          5.382,
          1.491
        ]
      ],
      "point_count": 206
    },
    {
      "id": "CUST_Level_00_17",
      "name": "AsBuilt Furniture 17",
      "category": "Furniture",
      "revit_category": "OST_Furniture",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.169,
      "height": 0.599,
      "area_m2": 0.187,
      "polygon": [
        [
          1.665,
          6.186
        ],
        [
          1.727,
          6.144
        ],
        [
          1.922,
          6.049
        ],
        [
          1.944,
          6.043
        ],
        [
          1.971,
          6.046
        ],
        [
          2.061,
          6.18
        ],
        [
          2.094,
          6.256
        ],
        [
          2.103,
          6.296
        ],
        [
          2.137,
          6.604
        ],
        [
          2.03,
          6.671
        ],
        [
          2.007,
          6.68
        ],
        [
          1.971,
          6.676
        ],
        [
          1.794,
          6.462
        ],
        [
          1.766,
          6.428
        ],
        [
          1.691,
          6.272
        ]
      ],
      "point_count": 205
    },
    {
      "id": "CUST_Level_00_18",
      "name": "AsBuilt Furniture 18",
      "category": "Furniture",
      "revit_category": "OST_Furniture",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.169,
      "height": 0.554,
      "area_m2": 0.174,
      "polygon": [
        [
          0.757,
          9.562
        ],
        [
          0.021,
          9.506
        ],
        [
          0.033,
          9.483
        ],
        [
          0.131,
          9.386
        ],
        [
          0.218,
          9.314
        ],
        [
          0.244,
          9.293
        ],
        [
          0.377,
          9.223
        ],
        [
          0.512,
          9.168
        ],
        [
          0.565,
          9.184
        ],
        [
          0.762,
          9.472
        ],
        [
          0.779,
          9.506
        ]
      ],
      "point_count": 191
    },
    {
      "id": "CUST_Level_00_19",
      "name": "AsBuilt MechanicalEquipment 19",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.744,
      "height": 0.546,
      "area_m2": 0.202,
      "polygon": [
        [
          12.901,
          -2.949
        ],
        [
          12.979,
          -2.593
        ],
        [
          12.963,
          -2.476
        ],
        [
          12.953,
          -2.447
        ],
        [
          12.836,
          -2.394
        ],
        [
          12.704,
          -2.345
        ],
        [
          12.68,
          -2.337
        ],
        [
          12.634,
          -2.342
        ],
        [
          12.584,
          -2.43
        ],
        [
          12.542,
          -2.513
        ],
        [
          12.516,
          -2.579
        ],
        [
          12.494,
          -2.636
        ],
        [
          12.476,
          -2.696
        ],
        [
          12.478,
          -2.727
        ]
      ],
      "point_count": 181
    },
    {
      "id": "CUST_Level_00_20",
      "name": "AsBuilt MechanicalEquipment 20",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.423,
      "height": 0.805,
      "area_m2": 0.205,
      "polygon": [
        [
          12.48,
          -4.005
        ],
        [
          12.572,
          -3.927
        ],
        [
          12.524,
          -3.797
        ],
        [
          12.334,
          -3.466
        ],
        [
          12.122,
          -3.412
        ],
        [
          12.046,
          -3.441
        ],
        [
          12.019,
          -3.48
        ],
        [
          12.049,
          -3.711
        ],
        [
          12.08,
          -3.864
        ]
      ],
      "point_count": 178
    },
    {
      "id": "CUST_Level_00_21",
      "name": "AsBuilt MechanicalEquipment 21",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.875,
      "height": 0.392,
      "area_m2": 0.281,
      "polygon": [
        [
          2.149,
          0.502
        ],
        [
          2.037,
          0.267
        ],
        [
          2.046,
          0.189
        ],
        [
          2.074,
          0.162
        ],
        [
          2.29,
          0.048
        ],
        [
          2.308,
          0.056
        ],
        [
          2.376,
          0.128
        ],
        [
          2.683,
          0.49
        ],
        [
          2.722,
          0.571
        ],
        [
          2.628,
          0.639
        ],
        [
          2.605,
          0.653
        ],
        [
          2.506,
          0.705
        ],
        [
          2.325,
          0.801
        ],
        [
          2.299,
          0.766
        ]
      ],
      "point_count": 173
    },
    {
      "id": "CUST_Level_00_22",
      "name": "AsBuilt MechanicalEquipment 22",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.742,
      "height": 0.568,
      "area_m2": 0.187,
      "polygon": [
        [
          10.193,
          -1.654
        ],
        [
          10.275,
          -1.575
        ],
        [
          10.36,
          -1.423
        ],
        [
          10.401,
          -1.31
        ],
        [
          10.358,
          -1.193
        ],
        [
          10.179,
          -1.117
        ],
        [
          10.083,
          -1.098
        ],
        [
          10.04,
          -1.134
        ],
        [
          9.986,
          -1.194
        ],
        [
          9.933,
          -1.391
        ],
        [
          9.928,
          -1.424
        ],
        [
          9.93,
          -1.476
        ],
        [
          9.932,
          -1.526
        ],
        [
          10.039,
          -1.606
        ]
      ],
      "point_count": 148
    },
    {
      "id": "CUST_Level_00_23",
      "name": "AsBuilt MechanicalEquipment 23",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.387,
      "height": 0.367,
      "area_m2": 0.219,
      "polygon": [
        [
          7.114,
          -1.373
        ],
        [
          7.067,
          -1.139
        ],
        [
          7.012,
          -1.098
        ],
        [
          6.868,
          -1.038
        ],
        [
          6.824,
          -1.032
        ],
        [
          6.723,
          -1.033
        ],
        [
          6.68,
          -1.076
        ],
        [
          6.627,
          -1.176
        ],
        [
          6.606,
          -1.432
        ],
        [
          6.743,
          -1.518
        ],
        [
          6.848,
          -1.577
        ],
        [
          6.935,
          -1.589
        ],
        [
          7.027,
          -1.532
        ],
        [
          7.105,
          -1.457
        ]
      ],
      "point_count": 123
    },
    {
      "id": "CUST_Level_00_24",
      "name": "AsBuilt SanitaryTerminal 24",
      "category": "SanitaryTerminal",
      "revit_category": "OST_PlumbingFixtures",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 0.408,
      "height": 0.399,
      "area_m2": 0.128,
      "polygon": [
        [
          10.135,
          -0.936
        ],
        [
          10.127,
          -0.961
        ],
        [
          10.147,
          -1.067
        ],
        [
          10.171,
          -1.072
        ],
        [
          10.557,
          -0.755
        ],
        [
          10.656,
          -0.663
        ],
        [
          10.671,
          -0.648
        ],
        [
          10.677,
          -0.639
        ],
        [
          10.523,
          -0.574
        ],
        [
          10.488,
          -0.565
        ],
        [
          10.321,
          -0.564
        ]
      ],
      "point_count": 121
    },
    {
      "id": "CUST_Level_00_25",
      "name": "AsBuilt MechanicalEquipment 25",
      "category": "MechanicalEquipment",
      "revit_category": "OST_MechanicalEquipment",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "base_z": 1.227,
      "height": 0.325,
      "area_m2": 0.173,
      "polygon": [
        [
          -6.698,
          -0.116
        ],
        [
          -6.61,
          -0.228
        ],
        [
          -6.522,
          -0.226
        ],
        [
          -6.492,
          -0.211
        ],
        [
          -6.28,
          0.03
        ],
        [
          -6.246,
          0.09
        ],
        [
          -6.178,
          0.314
        ],
        [
          -6.193,
          0.347
        ],
        [
          -6.426,
          0.323
        ],
        [
          -6.523,
          0.225
        ],
        [
          -6.61,
          0.119
        ],
        [
          -6.671,
          0.03
        ],
        [
          -6.687,
          -0.025
        ]
      ],
      "point_count": 96
    }
  ],
  "doors": [
    {
      "id": "OP_W_Level_00_02_1",
      "name": "Detected Door W_Level_00_02_1",
      "host": "W_Level_00_02",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 1.296,
      "width": 1.8,
      "height": 2.6,
      "sill_z": -0.031,
      "pos": [
        10.476,
        3.083,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_02_2",
      "name": "Detected Door W_Level_00_02_2",
      "host": "W_Level_00_02",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 8.046,
      "width": 0.7,
      "height": 2.6,
      "sill_z": -0.031,
      "pos": [
        7.267,
        -2.855,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_02_3",
      "name": "Detected Door W_Level_00_02_3",
      "host": "W_Level_00_02",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 9.446,
      "width": 0.7,
      "height": 2.6,
      "sill_z": -0.031,
      "pos": [
        6.602,
        -4.087,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_04_1",
      "name": "Detected Door W_Level_00_04_1",
      "host": "W_Level_00_04",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 11.978,
      "width": 1.1,
      "height": 2.43,
      "sill_z": -0.031,
      "pos": [
        12.03,
        -1.101,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_04_C2",
      "name": "Corner Door W_Level_00_04_2",
      "host": "W_Level_00_04",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 0.514,
      "width": 0.968,
      "height": 2.056,
      "sill_z": -0.031,
      "pos": [
        1.944,
        4.348,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_07_1",
      "name": "Detected Door W_Level_00_07_1",
      "host": "W_Level_00_07",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 3.483,
      "width": 0.7,
      "height": 2.11,
      "sill_z": -0.031,
      "pos": [
        1.618,
        -5.984,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_09_M1",
      "name": "Merged Door W_Level_00_09_1",
      "host": "W_Level_00_09",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 3.845,
      "width": 1.343,
      "height": 2.134,
      "sill_z": -0.031,
      "pos": [
        8.378,
        6.077,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_11_1",
      "name": "Detected Door W_Level_00_11_1",
      "host": "W_Level_00_11",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 3.25,
      "width": 0.7,
      "height": 2.177,
      "sill_z": -0.031,
      "pos": [
        10.811,
        -2.091,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_15_1",
      "name": "Detected Door W_Level_00_15_1",
      "host": "W_Level_00_15",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 0.65,
      "width": 0.7,
      "height": 2.162,
      "sill_z": -0.031,
      "pos": [
        10.203,
        -4.583,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_18_1",
      "name": "Detected Door W_Level_00_18_1",
      "host": "W_Level_00_18",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 0.75,
      "width": 0.7,
      "height": 2.162,
      "sill_z": -0.031,
      "pos": [
        9.243,
        -2.35,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_19_1",
      "name": "Detected Door W_Level_00_19_1",
      "host": "W_Level_00_19",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 1.1,
      "width": 0.8,
      "height": 2.169,
      "sill_z": -0.031,
      "pos": [
        11.191,
        -3.075,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_21_M1",
      "name": "Merged Door W_Level_00_21_1",
      "host": "W_Level_00_21",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 7.554,
      "width": 1.773,
      "height": 2.134,
      "sill_z": -0.031,
      "pos": [
        -1.494,
        -0.934,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_21_M2",
      "name": "Merged Door W_Level_00_21_2",
      "host": "W_Level_00_21",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 4.998,
      "width": 1.845,
      "height": 2.134,
      "sill_z": -0.031,
      "pos": [
        -0.279,
        1.315,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_21_M3",
      "name": "Merged Door W_Level_00_21_3",
      "host": "W_Level_00_21",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 2.482,
      "width": 1.85,
      "height": 2.134,
      "sill_z": -0.031,
      "pos": [
        0.917,
        3.529,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_42_C1",
      "name": "Corner Door W_Level_00_42_1",
      "host": "W_Level_00_42",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 0.484,
      "width": 0.909,
      "height": 2.156,
      "sill_z": -0.031,
      "pos": [
        10.97,
        -1.627,
        -0.031
      ]
    },
    {
      "id": "OP_W_Level_00_43_C1",
      "name": "Corner Door W_Level_00_43_1",
      "host": "W_Level_00_43",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Door",
      "offset": 1.057,
      "width": 0.686,
      "height": 2.155,
      "sill_z": -0.031,
      "pos": [
        -0.469,
        0.205,
        -0.031
      ]
    }
  ],
  "windows": [
    {
      "id": "WIN_W_Level_00_02_4",
      "name": "Detected Window W_Level_00_02_4",
      "host": "W_Level_00_02",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Window",
      "offset": 10.546,
      "width": 0.7,
      "height": 2.29,
      "sill_z": 0.766,
      "pos": [
        6.079,
        -5.055,
        0.766
      ]
    },
    {
      "id": "WIN_W_Level_00_06_1",
      "name": "Detected Window W_Level_00_06_1",
      "host": "W_Level_00_06",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Window",
      "offset": 7.05,
      "width": 0.7,
      "height": 1.389,
      "sill_z": 0.979,
      "pos": [
        10.276,
        4.665,
        0.979
      ]
    },
    {
      "id": "WIN_W_Level_00_14_1",
      "name": "Detected Window W_Level_00_14_1",
      "host": "W_Level_00_14",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "type": "Window",
      "offset": 0.45,
      "width": 0.9,
      "height": 1.567,
      "sill_z": 0.837,
      "pos": [
        10.422,
        -5.343,
        0.837
      ]
    }
  ],
  "spaces": [
    {
      "id": "SPACE_Level_00_01",
      "name": "Room Level_00_01",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "area_m2": 3.5,
      "elevation": -0.031,
      "height": 3.912,
      "polygon": [
        [
          12.742,
          -5.038
        ],
        [
          13.512,
          -3.612
        ],
        [
          11.611,
          -2.586
        ],
        [
          10.841,
          -4.011
        ]
      ]
    },
    {
      "id": "SPACE_Level_00_02",
      "name": "Room Level_00_02",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "area_m2": 4.73,
      "elevation": -0.031,
      "height": 3.912,
      "polygon": [
        [
          13.597,
          -3.454
        ],
        [
          14.367,
          -2.029
        ],
        [
          11.675,
          -0.574
        ],
        [
          11.589,
          -0.733
        ],
        [
          12.698,
          -1.331
        ],
        [
          12.612,
          -1.49
        ],
        [
          11.504,
          -0.891
        ],
        [
          10.905,
          -1.999
        ]
      ]
    },
    {
      "id": "SPACE_Level_00_03",
      "name": "Room Level_00_03",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "area_m2": 2.82,
      "elevation": -0.031,
      "height": 3.912,
      "polygon": [
        [
          11.813,
          -6.377
        ],
        [
          12.498,
          -5.11
        ],
        [
          10.597,
          -4.084
        ],
        [
          10.084,
          -5.034
        ],
        [
          10.876,
          -5.462
        ],
        [
          10.79,
          -5.62
        ],
        [
          9.998,
          -5.192
        ],
        [
          9.913,
          -5.351
        ]
      ]
    },
    {
      "id": "SPACE_Level_00_04",
      "name": "Room Level_00_04",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "area_m2": 6.51,
      "elevation": -0.031,
      "height": 3.912,
      "polygon": [
        [
          10.683,
          -3.925
        ],
        [
          11.453,
          -2.5
        ],
        [
          10.503,
          -1.987
        ],
        [
          9.989,
          -2.937
        ],
        [
          9.831,
          -2.851
        ],
        [
          9.673,
          -2.766
        ],
        [
          9.587,
          -2.924
        ],
        [
          9.501,
          -3.082
        ],
        [
          9.014,
          -3.228
        ],
        [
          8.855,
          -3.143
        ],
        [
          8.697,
          -3.057
        ],
        [
          9.185,
          -2.911
        ],
        [
          9.27,
          -2.753
        ],
        [
          9.356,
          -2.595
        ],
        [
          7.931,
          -1.825
        ],
        [
          7.588,
          -2.458
        ],
        [
          8.063,
          -2.715
        ],
        [
          7.978,
          -2.873
        ],
        [
          7.503,
          -2.616
        ],
        [
          7.075,
          -3.408
        ],
        [
          9.925,
          -4.948
        ],
        [
          10.268,
          -4.315
        ],
        [
          9.793,
          -4.058
        ],
        [
          9.707,
          -4.217
        ],
        [
          9.549,
          -4.131
        ],
        [
          9.39,
          -4.045
        ],
        [
          9.476,
          -3.887
        ],
        [
          10.195,
          -4.071
        ]
      ]
    },
    {
      "id": "SPACE_Level_00_05",
      "name": "Room Level_00_05",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "area_m2": 4.54,
      "elevation": -0.031,
      "height": 3.912,
      "polygon": [
        [
          10.088,
          -2.376
        ],
        [
          11.029,
          -0.634
        ],
        [
          9.287,
          0.307
        ],
        [
          8.174,
          -1.752
        ],
        [
          9.6,
          -2.522
        ]
      ]
    },
    {
      "id": "SPACE_Level_00_06",
      "name": "Room Level_00_06",
      "level_id": "Level_00",
      "level_name": "00_Ground_Floor",
      "area_m2": 35.64,
      "elevation": -0.031,
      "height": 3.912,
      "polygon": [
        [
          6.917,
          -3.323
        ],
        [
          8.97,
          0.478
        ],
        [
          1.527,
          4.499
        ],
        [
          1.441,
          4.341
        ],
        [
          2.233,
          3.913
        ],
        [
          2.148,
          3.755
        ],
        [
          1.356,
          4.183
        ],
        [
          0.586,
          2.757
        ],
        [
          1.377,
          2.33
        ],
        [
          0.693,
          1.063
        ],
        [
          0.535,
          1.148
        ],
        [
          0.791,
          1.623
        ],
        [
          0.158,
          1.966
        ],
        [
          -0.527,
          0.699
        ],
        [
          -0.368,
          0.613
        ],
        [
          -0.454,
          0.455
        ],
        [
          0.338,
          0.027
        ],
        [
          0.424,
          0.185
        ]
      ]
    }
  ],
  "qa_metrics": {
    "00_Ground_Floor": {
      "floor_z": -0.031,
      "ceiling_z": 3.881,
      "walls": 46,
      "columns": 2,
      "beams": 3,
      "doors": 16,
      "windows": 3,
      "wall_cloud_recall_10cm": 0.8062,
      "mean_surface_support": 0.536
    }
  },
  "plumbing_fixtures": [],
  "casework": [],
  "source_point_cloud": "C:\\Users\\ChristopherAllen\\OneDrive - Reisource\\PROJECTS\\NYC\\Eyes on Park\\EyesOnPark.e57"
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
