{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "assembly.constraint.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-assembly.constraint.edit.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/assembly.constraint.edit.md)

[Current command](../commands/assembly.constraint.edit.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/ConstraintType/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/ConstraintType/description `

**0.50.0**

```json
"The rule: mate (two planes against each other), flush (two planes facing the same way), distance (a plane or a point `offset` from a plane), concentric (two round faces on one axis), insert (two round edges at one centre: only a turn is left), parallel, perpendicular, angle (two planes or axes), tangent (a cylinder resting on a plane) or point_on_axis. Case, spaces, `_` and `-` are ignored; coincident and axis are also taken."
```

**0.52.0**

```json
"The rule: mate (two planes against each other), flush (two planes facing the same way), distance (a plane or a point `offset` from a plane), concentric (two round faces on one axis), insert (two round edges at one centre: only a turn is left), parallel, perpendicular, angle (two planes or axes), tangent (a cylinder resting on a plane), point_on_axis, or center (a plane aligned to the midplane of two parallel faces; at least one side needs `faces`). Case, spaces, `_` and `-` are ignored; coincident, axis and centered are also taken."
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /description ` | `` "What `joint.edit` returns: the joints that disagree with the solved placement, and those the\nsolve could not apply. Unless `quiet`, also each occurrence's degrees of freedom and the\noccurrences fixed in place." `` | `` "What `joint.edit` returns: the edited joint, the joints that disagree with the solved\nplacement, and those the solve could not apply. Unless `quiet`, also each occurrence's degrees\nof freedom and the occurrences fixed in place." `` |
| ` /properties/joint ` | **Not present** | ` {"description": "The edited joint, by id.", "format": "uint64", "minimum": 0, "type": "integer"} ` |
| ` /required ` | ` ["conflicts", "errors"] ` | ` ["joint", "conflicts", "errors"] ` |

Native metadata comparison only; runtime compatibility is not verified.
