{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.insert_gerber — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-file.insert_gerber.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.insert_gerber.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/component_bodies ` | **Not present** | `` {"default": null, "description": "A KiCad board only: STEP component models as `mesh` (the default) or `solid`.", "type": ["string", "null"]} `` |
| ` /properties/solder_mask ` | **Not present** | `` {"default": null, "description": "A KiCad board only: `none` (default) or `mesh`, front and back solder mask with openings.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
