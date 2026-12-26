{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.relink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-component.relink.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.relink.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RemovedMotionLink ` | See value pair 1 | See value pair 1 |
| ` /properties/removed_joints ` | **Not present** | ` {"description": "Joints the relink removed (their part is gone, or the linked design no longer has them),\nwith why.", "items": {"$ref": "#/$defs/JointDiagnostic"}, "type": "array"} ` |
| ` /properties/removed_motion_links ` | **Not present** | ` {"description": "Motion links (couplings between two joints) the relink removed, with why.", "items": {"$ref": "#/$defs/RemovedMotionLink"}, "type": "array"} ` |
| ` /required ` | ` ["component", "feature", "path", "previous_path", "geometry_changed", "warnings", "joint_errors", "joint_conflicts", "joint_deviations", "moved_occurrences"] ` | ` ["component", "feature", "path", "previous_path", "geometry_changed", "warnings", "joint_errors", "joint_conflicts", "joint_deviations", "moved_occurrences", "removed_joints", "removed_motion_links"] ` |

#### Value pair 1: ` /$defs/RemovedMotionLink `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A motion link a relink removed: the two joints it coupled, by id and name, and the value of\neach it tied (two links between the same joints tie different values).",
  "properties": {
    "a": {
      "description": "The driving joint, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "a_name": {
      "type": "string"
    },
    "b": {
      "description": "The driven joint, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "b_name": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ia": {
      "description": "The driving value's index, as `joint.list` gives it for the link.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "ib": {
      "description": "The driven value's index, as `joint.list` gives it for the link.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "why": {
      "type": "string"
    }
  },
  "required": [
    "a",
    "ia",
    "a_name",
    "b",
    "ib",
    "b_name",
    "why"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
