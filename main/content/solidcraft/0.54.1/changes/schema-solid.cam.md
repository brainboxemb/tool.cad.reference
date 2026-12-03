{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "solid.cam — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-solid.cam.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/solid.cam.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "CamLiftLaw": {
        "description": "Radial follower lift law for one angular stage.",
        "oneOf": [
          {
            "const": "dwell",
            "description": "Constant lift (zero velocity and acceleration).",
            "type": "string"
          },
          {
            "const": "linear",
            "description": "Constant radial velocity (Archimedean spiral).",
            "type": "string"
          },
          {
            "const": "harmonic",
            "description": "Simple harmonic motion.",
            "type": "string"
          },
          {
            "const": "cycloidal",
            "description": "Cycloidal displacement (zero velocity and acceleration at stage boundaries).",
            "type": "string"
          }
        ]
      },
      "CamPlane": {
        "description": "Origin plane on which the cam profile sketch is placed.",
        "oneOf": [
          {
            "const": "XY",
            "description": "World XY plane (axis along +Z).",
            "type": "string"
          },
          {
            "const": "XZ",
            "description": "World XZ plane (axis along -Y).",
            "type": "string"
          },
          {
            "const": "YZ",
            "description": "World YZ plane (axis along +X).",
            "type": "string"
          }
        ]
      },
      "CamStageParam": {
        "additionalProperties": false,
        "description": "One ordered angular stage of a parametric radial lift cam.",
        "properties": {
          "end_lift": {
            "description": "Radial lift above the base circle at the end of this stage (mm).",
            "format": "double",
            "type": "number"
          },
          "law": {
            "$ref": "#/$defs/CamLiftLaw",
            "description": "Motion law for this stage (`dwell`, `linear`, `harmonic`, `cycloidal`)."
          },
          "start_lift": {
            "default": null,
            "description": "Optional radial lift at the start of this stage (mm). Defaults to the previous stage's\n`end_lift`, or `0.0` for the first stage.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "sweep_deg": {
            "description": "Angular sweep in degrees (`> 0`, all stages must sum to 360).",
            "exclusiveMinimum": 0,
            "maximum": 360,
            "type": "number"
          }
        },
        "required": [
          "law",
          "sweep_deg",
          "end_lift"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Parameters for `solid.cam`.",
    "properties": {
      "base_radius": {
        "description": "Base circle radius `R0` of the cam surface at zero lift (mm, `> 0`, `<= 10000`).",
        "exclusiveMinimum": 0,
        "maximum": 10000,
        "type": "number"
      },
      "bore_diameter": {
        "default": null,
        "description": "Optional coaxial through-bore diameter in mm (`> 0`, requires `thickness`). Must leave at\nleast 0.5 mm wall inside the minimum cam surface radius.",
        "exclusiveMinimum": 0,
        "maximum": 10000,
        "type": [
          "number",
          "null"
        ]
      },
      "fit_tolerance": {
        "default": null,
        "description": "Maximum spline fit deviation from the exact cam profile in mm (`0.0001..=10`, default `0.01`).",
        "maximum": 10,
        "minimum": 0.0001,
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "default": null,
        "description": "Optional base name for the created sketch and solid body.",
        "type": [
          "string",
          "null"
        ]
      },
      "offset": {
        "default": null,
        "description": "Plane offset along the plane normal in mm (default `0`).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "plane": {
        "anyOf": [
          {
            "$ref": "#/$defs/CamPlane"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "Sketch plane (`XY`, `XZ`, or `YZ`; default `XY`)."
      },
      "roller_radius": {
        "default": null,
        "description": "Follower roller radius `r_f` in mm (`>= 0`, default `0` for knife-edge follower).",
        "maximum": 10000,
        "minimum": 0,
        "type": [
          "number",
          "null"
        ]
      },
      "samples_per_stage": {
        "default": null,
        "description": "Number of exact profile samples generated per stage (`8..=360`, default `36`).",
        "format": "uint",
        "maximum": 360,
        "minimum": 8,
        "type": [
          "integer",
          "null"
        ]
      },
      "stages": {
        "description": "Ordered angular stages whose sweeps sum to 360 degrees (1..=64 stages).",
        "items": {
          "$ref": "#/$defs/CamStageParam"
        },
        "type": "array"
      },
      "thickness": {
        "default": null,
        "description": "Optional extrusion thickness in mm (`> 0`). When provided, extrudes the closed cam sketch\ninto a solid body; when omitted, creates the closed cam profile sketch only.",
        "exclusiveMinimum": 0,
        "maximum": 10000,
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "base_radius",
      "stages"
    ],
    "title": "CamParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CamLiftLaw": {
        "description": "Radial follower lift law for one angular stage.",
        "oneOf": [
          {
            "const": "dwell",
            "description": "Constant lift (zero velocity and acceleration).",
            "type": "string"
          },
          {
            "const": "linear",
            "description": "Constant radial velocity (Archimedean spiral).",
            "type": "string"
          },
          {
            "const": "harmonic",
            "description": "Simple harmonic motion.",
            "type": "string"
          },
          {
            "const": "cycloidal",
            "description": "Cycloidal displacement (zero velocity and acceleration at stage boundaries).",
            "type": "string"
          }
        ]
      },
      "CamStageReport": {
        "description": "Analytical kinematic report for one stage of the generated cam.",
        "properties": {
          "c1_entry": {
            "description": "Whether `dR/dtheta` is C1-continuous across the entry boundary of this stage.",
            "type": "boolean"
          },
          "end_angle_deg": {
            "description": "Stage end angle in degrees.",
            "format": "double",
            "type": "number"
          },
          "end_lift": {
            "description": "Radial lift at stage end (mm).",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "law": {
            "$ref": "#/$defs/CamLiftLaw",
            "description": "Motion law of this stage."
          },
          "max_lever_radius": {
            "description": "Peak effective lever radius `max |dR/dtheta|` in this stage (mm/rad).",
            "format": "double",
            "type": "number"
          },
          "max_pressure_angle_deg": {
            "description": "Peak pressure angle `max |atan(R'/R_p)|` in this stage (degrees).",
            "format": "double",
            "type": "number"
          },
          "min_curvature_radius": {
            "description": "Minimum convex pitch-curve radius of curvature in this stage (mm), if any point is convex.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "start_angle_deg": {
            "description": "Stage start angle in degrees.",
            "format": "double",
            "type": "number"
          },
          "start_lift": {
            "description": "Radial lift at stage start (mm).",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "law",
          "start_angle_deg",
          "end_angle_deg",
          "start_lift",
          "end_lift",
          "max_lever_radius",
          "max_pressure_angle_deg",
          "min_curvature_radius",
          "c1_entry"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Result returned by `solid.cam`.",
    "properties": {
      "area_mm2": {
        "description": "Exact B-rep surface area of the extruded cam body in mm^2, when extruded.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "base_radius": {
        "description": "Base circle radius `R0` (mm).",
        "format": "double",
        "type": "number"
      },
      "body": {
        "description": "Name of the extruded solid body when `thickness` was supplied.",
        "type": [
          "string",
          "null"
        ]
      },
      "c0_continuous": {
        "description": "Whether every stage boundary and the 360-degree seam are C0-continuous.",
        "type": "boolean"
      },
      "c1_continuous": {
        "description": "Whether every stage boundary and the 360-degree seam are C1-continuous in `dR/dtheta`.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "fit_deviation_mm": {
        "description": "Maximum fitting deviation between the fitted spline(s) and exact sampled cam points (mm).",
        "format": "double",
        "type": "number"
      },
      "max_lever_radius": {
        "description": "Overall peak effective lever radius `max |dR/dtheta|` (mm/rad).",
        "format": "double",
        "type": "number"
      },
      "max_lift": {
        "description": "Maximum follower lift across the full 360-degree cycle (mm).",
        "format": "double",
        "type": "number"
      },
      "max_pressure_angle_deg": {
        "description": "Overall peak pressure angle (degrees).",
        "format": "double",
        "type": "number"
      },
      "min_curvature_radius": {
        "description": "Minimum convex pitch-curve radius of curvature over the full cycle (mm).",
        "format": "double",
        "type": "number"
      },
      "min_lift": {
        "description": "Minimum follower lift across the full 360-degree cycle (mm).",
        "format": "double",
        "type": "number"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "profile_curves": {
        "description": "Number of spline curves created in the profile sketch.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "roller_radius": {
        "description": "Follower roller radius `r_f` (mm).",
        "format": "double",
        "type": "number"
      },
      "sketch": {
        "description": "Feature id of the created closed cam profile sketch.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "stages": {
        "description": "Per-stage kinematic reports in input order.",
        "items": {
          "$ref": "#/$defs/CamStageReport"
        },
        "type": "array"
      },
      "volume_mm3": {
        "description": "Exact B-rep volume of the extruded cam body in mm^3, when extruded.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "sketch",
      "base_radius",
      "roller_radius",
      "max_lift",
      "min_lift",
      "max_lever_radius",
      "max_pressure_angle_deg",
      "min_curvature_radius",
      "c0_continuous",
      "c1_continuous",
      "profile_curves",
      "fit_deviation_mm",
      "stages"
    ],
    "title": "CamResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
