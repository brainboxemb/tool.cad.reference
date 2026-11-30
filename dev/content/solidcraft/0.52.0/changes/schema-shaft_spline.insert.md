{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "shaft_spline.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-shaft_spline.insert.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/shaft_spline.insert.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "AngleExpr": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          }
        ],
        "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
      },
      "LengthExpr": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          }
        ],
        "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
      },
      "MasterSplineParam": {
        "description": "The master spline, which lets the hub go on one way only.",
        "oneOf": [
          {
            "const": "none",
            "description": "No master spline: the hub goes on in as many positions as there are teeth.",
            "type": "string"
          },
          {
            "const": "tooth_out",
            "description": "One tooth is left out of the shaft and the hub keeps one wide tooth in its place.",
            "type": "string"
          },
          {
            "const": "wide_tooth",
            "description": "One space of the shaft is left uncut, which makes one wide tooth, and a tooth is left out of the hub.",
            "type": "string"
          }
        ]
      },
      "NumberExpr": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          }
        ],
        "description": "A number with no unit, or an expression such as \"k / 2\"."
      },
      "Point3": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "z": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              }
            },
            "required": [
              "x",
              "y",
              "z"
            ],
            "type": "object"
          }
        ],
        "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
      },
      "SplineKindParam": {
        "description": "The kind of teeth.",
        "oneOf": [
          {
            "const": "involute",
            "description": "Involute teeth, as a rack with a rounded tip cuts them: `module`, `pressure_angle`, `addendum`,\n`dedendum`, `root_fillet`, `profile_shift`, `thinning`; the fit `side_clearance`, `tip_clearance`,\n`hub_addendum`, `form_clearance`, `hub_root_round`.",
            "type": "string"
          },
          {
            "const": "straight",
            "description": "Straight-sided teeth with flanks parallel to the tooth's middle: `major_diameter`, `minor_diameter`,\n`tooth_width`, `root_round`, `tip_corner`, `tip_size`; the fit `side_clearance`, `major_clearance`,\n`minor_clearance`, `hub_root_round`, `hub_tip_round`.",
            "type": "string"
          },
          {
            "const": "serration",
            "description": "A serration: many small teeth whose flanks meet at `flank_angle`; otherwise as `straight`.",
            "type": "string"
          }
        ]
      },
      "SplineMakeParam": {
        "description": "Which part the command makes.",
        "oneOf": [
          {
            "const": "shaft",
            "description": "The splined shaft only.",
            "type": "string"
          },
          {
            "const": "hub",
            "description": "The hub only: a ring of `hub_diameter` with the opening that fits the shaft.",
            "type": "string"
          },
          {
            "const": "both",
            "description": "The shaft and its hub, as two bodies.",
            "type": "string"
          }
        ]
      },
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      },
      "TipCornerParam": {
        "description": "How the corners at the tips of a straight-sided or serrated shaft are finished.",
        "oneOf": [
          {
            "const": "plain",
            "description": "Left sharp.",
            "type": "string"
          },
          {
            "const": "chamfered",
            "description": "Cut at 45 degrees to the flank, starting `tip_size` down the flank from the sharp corner.",
            "type": "string"
          },
          {
            "const": "rounded",
            "description": "Rounded with a round of radius `tip_size` that touches the flank and the major circle.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Cut a spline into a picked shaft, a picked bore, or both, or make a new splined shaft, its hub, or both: the\nteeth that let a hub sit on a shaft and turn with it. The spline is one feature in the History, cut again on\nevery rebuild, and its numbers stay parameters. With no face picked the shaft stands on the origin along +Z,\nfrom z = 0 to `length`, and the hub is the same length around it. Angle 0 (the tooth on +X for a shaft along\nZ) comes from the world axes. Each number is a number or an expression: lengths in the design's unit, angles\nin degrees.",
    "properties": {
      "addendum": {
        "anyOf": [
          {
            "$ref": "#/$defs/NumberExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Involute: the height of the shaft's teeth above the pitch circle, in modules (default 0.5)."
      },
      "body_name": {
        "default": null,
        "description": "The new body's name.",
        "type": [
          "string",
          "null"
        ]
      },
      "body_names": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Names for the new bodies, in order."
      },
      "bore_face": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ],
        "description": "A point on the bore the hub's tooth spaces are cut into."
      },
      "bore_start": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ],
        "description": "A point on the face the hub's teeth start from, as `shaft_start` is for the shaft. Only with `bore_face`.\nLeft out, they start at the end of the bore nearest `bore_face`."
      },
      "cutter_diameter": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The cutter's diameter: each tooth space cut into a picked shaft ends in the curve the cutter leaves.\nWithout it the spaces end square. Only with `shaft_face`, and more than twice the depth of the teeth."
      },
      "dedendum": {
        "anyOf": [
          {
            "$ref": "#/$defs/NumberExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Involute: the depth of the shaft's spaces below the pitch circle, in modules (default 0.85)."
      },
      "end_chamfer": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "A chamfer on the ends of the shaft's teeth, running this far along the shaft. Alone it is at 45 degrees\nand runs as far in from the major diameter; `end_chamfer_distance2` or `end_chamfer_angle` sets how far\nin it runs. On a picked shaft: on the end the teeth start from, and on the far end where the teeth run\nthe whole face. On a new shaft: on both ends. The spline cuts it itself, so it is made again at the\nshaft's size and tooth count whenever they change. Without it the teeth end square. Only when a shaft\nis cut or made."
      },
      "end_chamfer_angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The End chamfer as a distance and an angle: its slope to the shaft's surface, above 0 and below 90\ndegrees, so it runs `end_chamfer` times the angle's tangent in from the major diameter. Only with\n`end_chamfer`, and not with `end_chamfer_distance2`."
      },
      "end_chamfer_distance2": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The End chamfer as two distances: how far in from the major diameter it runs, more than 0 and at most\n100000 mm (`end_chamfer` is how far along the shaft). Only with `end_chamfer`, and not with\n`end_chamfer_angle`."
      },
      "entry_chamfer": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "A chamfer where the teeth run out of the hub's bore, running this far into the bore. Alone it is at 45\ndegrees and runs as far out from the tops of the hub's teeth; `entry_chamfer_distance2` or\n`entry_chamfer_angle` sets how far out it runs. In a picked bore: at the entry the teeth start from, and\nat the far end where the teeth run the whole bore. In a new hub: at both ends. Without it the hub's\nteeth end square. Only when a hub is cut or made."
      },
      "entry_chamfer_angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The Entry chamfer as a distance and an angle: its slope to the bore's surface, above 0 and below 90\ndegrees, so it runs `entry_chamfer` times the angle's tangent out from the tops of the hub's teeth.\nOnly with `entry_chamfer`, and not with `entry_chamfer_distance2`."
      },
      "entry_chamfer_distance2": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The Entry chamfer as two distances: how far out from the tops of the hub's teeth it runs, more than 0\nand at most 100000 mm (`entry_chamfer` is how far into the bore). Only with `entry_chamfer`, and not\nwith `entry_chamfer_angle`."
      },
      "flank_angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Serration: the angle between the two flanks of a tooth, above 0 and at most 170 degrees (default 90)."
      },
      "form_clearance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Involute: the least gap kept between the hub's tips and the start of the shaft's root fillet (default 0)."
      },
      "hub_addendum": {
        "anyOf": [
          {
            "$ref": "#/$defs/NumberExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Involute: how far the hub's teeth reach inward from the pitch circle, in modules (default 0.5)."
      },
      "hub_diameter": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The outside diameter of a new hub: required when a new hub is made, and refused otherwise (also when a\nface is picked). It must leave a rim around the hub's spaces at least half as deep as the teeth."
      },
      "hub_root_round": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The radius of the rounds in the corners of the hub's spaces (default 0)."
      },
      "hub_tip_round": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Straight and serration: the radius of the rounds at the corners of the hub's teeth (default 0)."
      },
      "length": {
        "$ref": "#/$defs/LengthExpr",
        "description": "How far the teeth run along the shaft, from 0.001 to 100000 mm."
      },
      "major_clearance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Straight and serration: the gap between the shaft's tips and the bottom of the hub's spaces. Required."
      },
      "major_diameter": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Straight and serration: the diameter over the shaft's tips. Required, but with `shaft_face` it may be left\nout: it is then the shaft's own diameter."
      },
      "make": {
        "anyOf": [
          {
            "$ref": "#/$defs/SplineMakeParam"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "With no face picked: which part to make (default: shaft)."
      },
      "master_angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "With a master spline: where its middle sits, in degrees counter-clockwise from angle 0, from -360 to 360\n(default 0). The whole spline, shaft and hub together, is turned by at most half a pitch to put it exactly\nthere. Refused without a master spline."
      },
      "master_spline": {
        "anyOf": [
          {
            "$ref": "#/$defs/MasterSplineParam"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "The master spline (default none)."
      },
      "minor_clearance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Straight and serration: the gap between the hub's tips and the shaft's minor circle. Required."
      },
      "minor_diameter": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Straight and serration: the diameter at the bottom of the shaft's spaces. Required."
      },
      "module": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Involute: the module, the pitch diameter divided by the count of teeth. Required, but with `shaft_face` it\nmay be left out: the spline then takes the shaft's own diameter."
      },
      "name": {
        "default": null,
        "description": "The feature's name in the timeline.",
        "type": [
          "string",
          "null"
        ]
      },
      "participants": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
      },
      "pressure_angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Involute: the pressure angle, above 1 and at most 50 degrees (default 30)."
      },
      "profile_shift": {
        "anyOf": [
          {
            "$ref": "#/$defs/NumberExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Involute: the profile shift in modules; positive moves tips and roots outward (default 0)."
      },
      "root_fillet": {
        "anyOf": [
          {
            "$ref": "#/$defs/NumberExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Involute: the radius of the cutter's tip corner, which makes the root fillet, in modules (default 0.4)."
      },
      "root_round": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Straight and serration: the radius where the shaft's flanks meet its minor circle (default 0, sharp)."
      },
      "shaft_face": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ],
        "description": "A point on the outside of the shaft the tooth spaces are cut into. With a face picked, `make` is not\nneeded: a shaft face cuts the shaft, a bore face cuts the hub, both cut both."
      },
      "shaft_start": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ],
        "description": "A point on the face the shaft's teeth start from: the shaft's end, a shoulder, a chamfer or a round. The\nteeth start at the end of the shaft's round face nearest it and run into the face for `length`. Only with\n`shaft_face`. Left out, they start at the end nearest `shaft_face`, and that end is stored as the start."
      },
      "side_clearance": {
        "$ref": "#/$defs/LengthExpr",
        "description": "The play between the flanks. Involute: both sides together, as an arc on the pitch circle. Straight and\nserration: on each side, square to the flanks. Required."
      },
      "teeth": {
        "$ref": "#/$defs/NumberExpr",
        "description": "How many teeth, a whole number: 3 to 2000 for involute teeth, 2 to 2000 for the others."
      },
      "thinning": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Involute: the length taken off each tooth's thickness on the pitch circle (default 0)."
      },
      "tip_clearance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Involute: the gap between the shaft's tips and the hub's roots, above 0. Required."
      },
      "tip_corner": {
        "anyOf": [
          {
            "$ref": "#/$defs/TipCornerParam"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "Straight and serration: how the corners at the shaft's tips are finished (default plain)."
      },
      "tip_size": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Straight and serration: the chamfer's length down the flank, or the round's radius. Required for\nchamfered or rounded corners."
      },
      "tooth_width": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Straight: the width of a tooth between its two parallel flanks. Required."
      },
      "type": {
        "$ref": "#/$defs/SplineKindParam",
        "description": "The kind of teeth: involute, straight or serration."
      }
    },
    "required": [
      "type",
      "teeth",
      "length",
      "side_clearance"
    ],
    "title": "ShaftSplineParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FeatureNotice": {
        "description": "Something a feature's result tells the user without stopping them, with an action to take.",
        "properties": {
          "action": {
            "$ref": "#/$defs/NoticeAction",
            "description": "The command that changes the feature as the notice offers."
          },
          "contact": {
            "description": "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold).",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "message": {
            "description": "The text to show.",
            "type": "string"
          }
        },
        "required": [
          "message",
          "contact",
          "action"
        ],
        "type": "object"
      },
      "MasterSplineMade": {
        "description": "Where the master spline is, as made.",
        "properties": {
          "angle": {
            "description": "The angle asked for, in degrees.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "form": {
            "$ref": "#/$defs/MasterSplineParam",
            "description": "`tooth_out` or `wide_tooth`."
          },
          "tooth": {
            "description": "The tooth left out, or for a wide tooth the tooth before the space that is filled, counted\ncounter-clockwise from the tooth at angle 0 before the turn.",
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "turn": {
            "description": "How far the whole spline was turned to put the master spline at its angle, in degrees.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "form",
          "angle",
          "tooth",
          "turn"
        ],
        "type": "object"
      },
      "MasterSplineParam": {
        "description": "The master spline, which lets the hub go on one way only.",
        "oneOf": [
          {
            "const": "none",
            "description": "No master spline: the hub goes on in as many positions as there are teeth.",
            "type": "string"
          },
          {
            "const": "tooth_out",
            "description": "One tooth is left out of the shaft and the hub keeps one wide tooth in its place.",
            "type": "string"
          },
          {
            "const": "wide_tooth",
            "description": "One space of the shaft is left uncut, which makes one wide tooth, and a tooth is left out of the hub.",
            "type": "string"
          }
        ]
      },
      "NoticeAction": {
        "description": "A command a notice offers to run.",
        "properties": {
          "command": {
            "description": "The command's id.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "label": {
            "description": "The action's label.",
            "type": "string"
          },
          "params": {
            "description": "Its parameters."
          }
        },
        "required": [
          "label",
          "command",
          "params"
        ],
        "type": "object"
      },
      "SplineKindParam": {
        "description": "The kind of teeth.",
        "oneOf": [
          {
            "const": "involute",
            "description": "Involute teeth, as a rack with a rounded tip cuts them: `module`, `pressure_angle`, `addendum`,\n`dedendum`, `root_fillet`, `profile_shift`, `thinning`; the fit `side_clearance`, `tip_clearance`,\n`hub_addendum`, `form_clearance`, `hub_root_round`.",
            "type": "string"
          },
          {
            "const": "straight",
            "description": "Straight-sided teeth with flanks parallel to the tooth's middle: `major_diameter`, `minor_diameter`,\n`tooth_width`, `root_round`, `tip_corner`, `tip_size`; the fit `side_clearance`, `major_clearance`,\n`minor_clearance`, `hub_root_round`, `hub_tip_round`.",
            "type": "string"
          },
          {
            "const": "serration",
            "description": "A serration: many small teeth whose flanks meet at `flank_angle`; otherwise as `straight`.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `shaft_spline.insert` returns: a feature command's reply (the one Shaft Spline feature and the bodies),\nwith the kernel's numbers.",
    "properties": {
      "base_diameter": {
        "description": "Involute: the base diameter, from which the flanks unwind.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "changed_bodies": {
        "description": "Bodies that were there before and now have other geometry.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The new feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "flank_tolerance": {
        "description": "Involute: how far the outlines given to the kernel for the flanks and fillets may be from the true curves,\nin mm.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "form_diameter": {
        "description": "Involute: the diameter at which the shaft's involute flank starts above its root fillet.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "form_gap": {
        "description": "Involute: the gap between the hub's tips and the start of the shaft's root fillet.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "hub_major_diameter": {
        "description": "The diameter at the bottom of the hub's spaces.",
        "format": "double",
        "type": "number"
      },
      "hub_minor_diameter": {
        "description": "The diameter over the tips of the hub's teeth.",
        "format": "double",
        "type": "number"
      },
      "master_spline": {
        "anyOf": [
          {
            "$ref": "#/$defs/MasterSplineMade"
          },
          {
            "type": "null"
          }
        ],
        "description": "The master spline, when there is one."
      },
      "ms": {
        "description": "How long the feature took to evaluate, in milliseconds.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "description": "The new feature's name.",
        "type": "string"
      },
      "notice": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureNotice"
          },
          {
            "type": "null"
          }
        ],
        "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "pitch_diameter": {
        "description": "Involute: the pitch diameter, module times teeth.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "positions": {
        "description": "In how many positions the hub goes on the shaft: the count of teeth, or 1 with a master spline.",
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "root_gap": {
        "description": "The gap between the hub's tips and the shaft's roots.",
        "format": "double",
        "type": "number"
      },
      "shaft_major_diameter": {
        "description": "The diameter over the shaft's tips.",
        "format": "double",
        "type": "number"
      },
      "shaft_minor_diameter": {
        "description": "The diameter at the bottom of the shaft's spaces.",
        "format": "double",
        "type": "number"
      },
      "sharp_tip_diameter": {
        "description": "Serration: the diameter at which a tooth's flanks, carried on, would meet.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "side_clearance_each": {
        "description": "The gap between the flanks on each side with the hub centred.",
        "format": "double",
        "type": "number"
      },
      "teeth": {
        "description": "The count of teeth.",
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "tip_gap": {
        "description": "The gap between the shaft's tips and the hub's roots.",
        "format": "double",
        "type": "number"
      },
      "turning_play": {
        "description": "How far the hub turns on the shaft either way from centred before a flank touches.",
        "format": "double",
        "type": "number"
      },
      "type": {
        "$ref": "#/$defs/SplineKindParam",
        "description": "The kind of teeth."
      },
      "undercut": {
        "description": "Involute: whether the cutter undercuts the shaft's flanks.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "warning": {
        "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "feature",
      "name",
      "bodies",
      "created_bodies",
      "changed_bodies",
      "removed_bodies",
      "warning",
      "ms",
      "type",
      "teeth",
      "shaft_major_diameter",
      "shaft_minor_diameter",
      "hub_major_diameter",
      "hub_minor_diameter",
      "side_clearance_each",
      "tip_gap",
      "root_gap",
      "turning_play",
      "positions"
    ],
    "title": "ShaftSplineAdded",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
