{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.project — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.project.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.project.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/SketchTarget ` | **Not present** | ` {"anyOf": [{"minimum": 0, "type": "integer"}, {"type": "string"}], "description": "The sketch: its feature id or its name (default: the one being edited)."} ` |
| ` /properties/sketch ` | **Not present** | ` {"$ref": "#/$defs/SketchTarget", "description": "The sketch to project into, by id or name (default: the one being edited), such as a model\nannotation plane's (RFC 0025), which is never opened for editing."} ` |

Native metadata comparison only; runtime compatibility is not verified.
