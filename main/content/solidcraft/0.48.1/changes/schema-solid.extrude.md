{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "solid.extrude — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-solid.extrude.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/solid.extrude.md)

[Current command](../commands/solid.extrude.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/symmetric_offset ` | **Not present** | ` {"default": null, "description": "When symmetric extrude is offset, offset both directions symmetrically away from the sketch\nplane, leaving a clearance gap between the two sides.", "type": ["boolean", "null"]} ` |

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NoticeAction/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
