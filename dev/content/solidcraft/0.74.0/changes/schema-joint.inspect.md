{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "joint.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-joint.inspect.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/JointDriveResult ` | See value pair 1 | See value pair 1 |
| ` /$defs/ValueDynamics/properties/armature ` | **Not present** | ` {"description": "The rotor inertia a motor adds at the joint, in kg m² or kg.", "format": "double", "type": ["number", "null"]} ` |
| ` /$defs/ValueDynamics/properties/drive ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/JointDriveResult"}, {"type": "null"}], "description": "The position drive, `null` when there is none."} `` |
| ` /$defs/ValueDynamics/required ` | ` ["effort", "velocity", "damping", "friction"] ` | ` ["effort", "velocity", "damping", "friction", "armature", "drive"] ` |

#### Value pair 1: ` /$defs/JointDriveResult `

**0.73.0**

Not present.

**0.74.0**

```json
{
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
```

Native metadata comparison only; runtime compatibility is not verified.
