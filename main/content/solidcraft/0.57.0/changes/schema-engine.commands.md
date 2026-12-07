{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "engine.commands — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-engine.commands.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/engine.commands.md)

[Current command](../commands/engine.commands.md)

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/CommandEntry/properties/state ` | **Not present** | ` {"$ref": "#/$defs/CommandState"} ` |
| ` /$defs/CommandEntry/required ` | ` ["id", "label", "tab", "panel", "icon", "shortcut", "params", "enabled", "disabled_reason"] ` | ` ["id", "label", "tab", "panel", "icon", "shortcut", "params", "enabled", "state", "disabled_reason"] ` |
| ` /$defs/CommandState ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /$defs/CommandState `

**0.56.0**

Not present.

**0.57.0**

```json
{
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
```

Native metadata comparison only; runtime compatibility is not verified.
