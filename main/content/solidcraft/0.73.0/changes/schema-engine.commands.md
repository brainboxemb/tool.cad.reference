{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "engine.commands — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-engine.commands.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/engine.commands.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | ` "List every command: its id, label, place on the toolbar, icon, shortcut, parameter prose and\nwhether it can run now." ` | ` "List every command: its id, label, category, ribbon placements, icon, shortcut, parameter prose and\nwhether it can run now." ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/CommandEntry/properties/label/description ` | **Not present** | ` "The command’s own label, not its ribbon caption." ` |
| ` /$defs/CommandEntry/properties/panel/description ` | ` "The panel of that tab." ` | ` "The command’s own category, not its ribbon placement." ` |
| ` /$defs/CommandEntry/properties/ribbon ` | **Not present** | ` {"description": "Default built-in ribbon placements, in English; empty when absent.", "items": {"$ref": "#/$defs/Placement"}, "type": "array"} ` |
| ` /$defs/CommandEntry/properties/tab/description ` | ` "The toolbar tab it is on; empty when it is on none." ` | ` "The command’s legacy tab category, not its ribbon placement." ` |
| ` /$defs/CommandEntry/required ` | ` ["id", "label", "tab", "panel", "icon", "shortcut", "params", "enabled", "state", "disabled_reason"] ` | ` ["id", "label", "tab", "panel", "ribbon", "icon", "shortcut", "params", "enabled", "state", "disabled_reason"] ` |
| ` /$defs/Placement ` | See value pair 6 | See value pair 6 |

#### Value pair 6: ` /$defs/Placement `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "One default placement, before user customisation or responsive overflow.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "type": "string"
    },
    "in_menu": {
      "description": "True for a group menu entry rather than a promoted button.",
      "type": "boolean"
    },
    "label": {
      "type": "string"
    },
    "tab": {
      "type": "string"
    }
  },
  "required": [
    "tab",
    "group",
    "label",
    "in_menu"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
