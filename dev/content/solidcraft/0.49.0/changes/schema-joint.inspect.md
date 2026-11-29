{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "joint.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-joint.inspect.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/joint.inspect.md)

[Current command](../commands/joint.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /$defs/NamedValue/properties/dynamics ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ValueDynamics"}, {"type": "null"}], "description": "What a simulator reads for it (`joint.dynamics`), or `null` for none saved."} `` |
| ` /$defs/NamedValue/required ` | ` ["name", "value", "unit", "limits"] ` | ` ["name", "value", "unit", "limits", "dynamics"] ` |
| ` /$defs/ValueDynamics ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /$defs/ValueDynamics `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "description": "A joint value's saved dynamics, in SI (`joint.dynamics`); each `null` when not set.",
  "properties": {
    "damping": {
      "description": "Damping, in N s/m or N m s/rad.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "effort": {
      "description": "The most force or torque, in N or N m.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "friction": {
      "description": "Friction, in N or N m.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "velocity": {
      "description": "The highest speed, in m/s or rad/s.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "effort",
    "velocity",
    "damping",
    "friction"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
