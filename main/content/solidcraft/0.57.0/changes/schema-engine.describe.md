{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "engine.describe — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-engine.describe.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/engine.describe.md)

[Current command](../commands/engine.describe.md)

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/state ` | **Not present** | ` {"$ref": "#/$defs/CommandState"} ` |
| ` /required ` | ` ["id", "label", "params", "input", "output"] ` | ` ["id", "label", "state", "params", "input", "output"] ` |

#### Value pair 1: ` /$defs `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "CommandState": {
    "properties": {
      "checked": {
        "description": "The toggle's value, or None for a command without a single check mark.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "pressed": {
        "description": "A tool is running, a window is open, or the command's effect is active.",
        "type": "boolean"
      }
    },
    "required": [
      "checked",
      "pressed"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
