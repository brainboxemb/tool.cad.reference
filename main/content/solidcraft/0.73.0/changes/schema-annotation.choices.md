{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "annotation.choices — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-annotation.choices.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.choices.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ModelPickKind ` | **Not present** | ` {"description": "What a model frame is on: a surface (a face or an edge), or a size dimension on its plane.", "enum": ["surface", "size"], "type": "string"} ` |
| ` /$defs/PickKind ` | ` {"enum": ["surface", "size"], "type": "string"} ` | **Not present** |
| ` /properties/pick/$ref ` | ` "#/$defs/PickKind" ` | ` "#/$defs/ModelPickKind" ` |

Native metadata comparison only; runtime compatibility is not verified.
