{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.finish_options — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-form.prototype.finish_options.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.finish_options.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs ` | **Not present** | ` {"ResultKind": {"description": "What a Form makes when it is finished: a solid (its cage must be closed) or a surface body.", "enum": ["solid", "surface"], "type": "string"}} ` |
| ` /properties/result ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ResultKind"}, {"type": "null"}], "description": "What Finish makes. Kept on the Form itself, not among the staged options."} ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs ` | **Not present** | ` {"ResultKind": {"description": "What a Form makes when it is finished: a solid (its cage must be closed) or a surface body.", "enum": ["solid", "surface"], "type": "string"}} ` |
| ` /properties/result ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ResultKind"}, {"type": "null"}], "description": "What Finish makes. Kept on the Form itself, not among the staged options."} ` |

Native metadata comparison only; runtime compatibility is not verified.
