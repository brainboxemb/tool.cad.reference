{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "solid.coil — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-solid.coil.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/solid.coil.md)

[Current command](../commands/solid.coil.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CoilEndCutParam ` | **Not present** | ` {"description": "Where the wire ends: axial (the default), in a plane through the coil's axis, or square, across the wire. Any case.", "enum": ["axial", "square"], "type": "string"} ` |
| ` /properties/end_cut ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/CoilEndCutParam"}, {"type": "null"}], "description": "Where the wire ends: in a plane through the axis (axial, the default) or square to the\nwire. Refused with `sketch`."} `` |

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NoticeAction/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
