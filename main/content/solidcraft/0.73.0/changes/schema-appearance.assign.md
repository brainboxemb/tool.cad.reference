{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "appearance.assign — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-appearance.assign.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/appearance.assign.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/entry ` | **Not present** | `` {"default": null, "description": "A library appearance entry's id (`library.entry.list`), in place of the look keys: its\nlook, copied into the design with a receipt (`library.entry.status`).", "type": ["string", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/entry ` | **Not present** | `` {"description": "The library entry the look was copied from, when `entry` gave it.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
