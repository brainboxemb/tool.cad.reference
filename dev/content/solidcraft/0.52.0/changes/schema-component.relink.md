{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "component.relink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-component.relink.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/component.relink.md)

[Current command](../commands/component.relink.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/JointDeviation ` | See value pair 1 | See value pair 1 |
| ` /$defs/MovedOccurrence ` | See value pair 2 | See value pair 2 |
| ` /properties/joint_deviations ` | **Not present** | ` {"description": "Joints on the relinked component whose resolved origin shifted or rotated.", "items": {"$ref": "#/$defs/JointDeviation"}, "type": "array"} ` |
| ` /properties/joint_errors/description ` | ` "Joints that no longer solve." ` | ` "Joints that no longer solve, or whose resolved face became incompatible after the relink." ` |
| ` /properties/moved_occurrences ` | **Not present** | ` {"description": "Occurrences whose solved world pose moved after the relink.", "items": {"$ref": "#/$defs/MovedOccurrence"}, "type": "array"} ` |
| ` /required ` | ` ["component", "feature", "path", "previous_path", "geometry_changed", "warnings", "joint_errors", "joint_conflicts"] ` | ` ["component", "feature", "path", "previous_path", "geometry_changed", "warnings", "joint_errors", "joint_conflicts", "joint_deviations", "moved_occurrences"] ` |

#### Value pair 1: ` /$defs/JointDeviation `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "A joint origin whose resolved face or frame moved or rotated after a relink.",
  "properties": {
    "face": {
      "description": "Persistent face name on that side, when the origin references a named face.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "incompatible": {
      "description": "Whether the resolved normal/axis rotated sharply (>= 45°), indicating a likely re-binding\nto a different face.",
      "type": "boolean"
    },
    "joint": {
      "description": "The joint, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "type": "string"
    },
    "normal_angle_deg": {
      "description": "Angle in degrees between the resolved frame's Z axis (face normal or round axis) before and after.",
      "format": "double",
      "type": "number"
    },
    "origin_shift_mm": {
      "description": "Distance in mm between the resolved origin before and after the relink.",
      "format": "double",
      "type": "number"
    },
    "side": {
      "description": "Which side of the joint deviated (`\"a\"` or `\"b\"`).",
      "type": "string"
    }
  },
  "required": [
    "joint",
    "name",
    "side",
    "origin_shift_mm",
    "normal_angle_deg",
    "incompatible"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/MovedOccurrence `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "An occurrence whose solved world pose changed as a result of a relink.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "occurrence": {
      "description": "The occurrence, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "rotation_deg": {
      "description": "World-space rotation change of the occurrence frame in degrees.",
      "format": "double",
      "type": "number"
    },
    "translation_mm": {
      "description": "World-space translation shift of the occurrence origin in mm.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "occurrence",
    "name",
    "translation_mm",
    "rotation_deg"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
