{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "body.print_face — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-body.print_face.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/body.print_face.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/saved_with_design ` | **Not present** | ` {"description": "Whether a save keeps the body's print face in the design's file. False when a face was\nmarked and print faces are not kept (#11512): the design keeps it for this session only.\nTrue after a clear.", "type": "boolean"} ` |
| ` /required ` | ` ["body"] ` | ` ["body", "saved_with_design"] ` |

Native metadata comparison only; runtime compatibility is not verified.
