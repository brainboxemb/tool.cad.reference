{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "appearance.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-appearance.list.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/appearance.list.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/EmissiveReply ` | See value pair 1 | See value pair 1 |
| ` /$defs/LookInDesign/properties/emissive ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/EmissiveReply"}, {"type": "null"}], "description": "Its glow, when it has one."} ` |
| ` /$defs/LookReply/properties/emissive ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/EmissiveReply"}, {"type": "null"}], "description": "Its glow, when it has one."} ` |

#### Value pair 1: ` /$defs/EmissiveReply `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A look's glow, as the appearance commands report it.",
  "properties": {
    "color": {
      "description": "`\"#rrggbb\"`.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "strength": {
      "description": "Above 0; 1 gives off exactly that colour.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "color",
    "strength"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
