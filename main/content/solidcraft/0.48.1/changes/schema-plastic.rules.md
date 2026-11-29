{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "plastic.rules — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-plastic.rules.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/plastic.rules.md)

[Current command](../commands/plastic.rules.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/RuleExpressions/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuleInfo/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuleValues/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuleValuesOrError/anyOf ` | ` [{"$ref": "#/$defs/RuleValues"}, {"properties": {"error": {"type": "string"}}, "required": ["error"], "type": "object"}] ` | ` [{"$ref": "#/$defs/RuleValues"}, {"properties": {"error": {"type": "string"}, "finished_sketch": {"description": "Name of the sketch finished before this edit started.", "type": "string"}}, "required": ["error"], "type": "object"}] ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
