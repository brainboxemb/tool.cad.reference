{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "joint.dynamics — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-joint.dynamics.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.dynamics.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/armature ` | **Not present** | ` {"default": null, "description": "The rotor inertia a motor adds at the joint through its gearing, in kg m² (a turning value)\nor kg (a sliding one). 0 or more.", "format": "double", "type": ["number", "null"]} ` |
| ` /properties/drive_damping ` | **Not present** | `` {"default": null, "description": "The drive's damping, in N m s/rad or N s/m. 0 or more; needs `drive_stiffness`. Default: 0.", "format": "double", "type": ["number", "null"]} `` |
| ` /properties/drive_stiffness ` | **Not present** | `` {"default": null, "description": "A position drive's stiffness, in N m/rad or N/m: a drive holds the value at\n`drive_target`, its output limited by `effort`. 0 or more. Default: no drive.", "format": "double", "type": ["number", "null"]} `` |
| ` /properties/drive_target ` | **Not present** | `` {"default": null, "description": "The drive's target, in rad or m; needs `drive_stiffness`. Default: 0.", "format": "double", "type": ["number", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/armature ` | **Not present** | ` {"description": "The armature now saved.", "format": "double", "type": ["number", "null"]} ` |
| ` /properties/drive ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/JointDriveResult"}, {"type": "null"}], "description": "The drive now saved."} ` |
| ` /required ` | ` ["joint", "index", "effort", "velocity", "damping", "friction"] ` | ` ["joint", "index", "effort", "velocity", "damping", "friction", "armature", "drive"] ` |

#### Value pair 1: ` /$defs `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "JointDriveResult": {
    "description": "A position drive as `joint.dynamics` and `joint.list` return it.",
    "properties": {
      "damping": {
        "description": "N m s/rad or N s/m.",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "stiffness": {
        "description": "N m/rad or N/m.",
        "format": "double",
        "type": "number"
      },
      "target": {
        "description": "rad or m.",
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "stiffness",
      "damping",
      "target"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
