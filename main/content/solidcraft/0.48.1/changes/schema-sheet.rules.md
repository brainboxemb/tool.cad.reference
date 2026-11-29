{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sheet.rules — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sheet.rules.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sheet.rules.md)

[Current command](../commands/sheet.rules.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ListedRule/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuleReply/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RuleValuesReply/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
