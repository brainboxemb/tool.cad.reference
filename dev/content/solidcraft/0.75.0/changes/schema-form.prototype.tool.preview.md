{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "form.prototype.tool.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-form.prototype.tool.preview.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.tool.preview.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/Topology/properties/within ` | See value pair 1 | See value pair 1 |
| ` /$defs/Weld/properties/first_edge/description ` | **Not present** | ` "A free edge of the opening on this Form and one on the other: the two equal openings join." ` |
| ` /$defs/Weld/properties/first_edge/type ` | ` "array" ` | ` ["array", "null"] ` |
| ` /$defs/Weld/properties/second_edge/type ` | ` "array" ` | ` ["array", "null"] ` |
| ` /$defs/Weld/properties/within ` | **Not present** | ` {"description": "Instead of the openings, a distance in mm: every rim point of the other Form at most this\nfar from a rim point of this one joins it.", "format": "double", "type": ["number", "null"]} ` |
| ` /$defs/Weld/required ` | ` ["other", "first_edge", "second_edge"] ` | ` ["other"] ` |

#### Value pair 1: ` /$defs/Topology/properties/within `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "Weld within a distance, in mm: every two points on open rims at most this far apart join\n(only the picked `vertices` when there are any), instead of the picked points into one.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/WeldReply ` | See value pair 1 | See value pair 1 |
| ` /properties/weld ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/WeldReply"}, {"type": "null"}], "description": "What a Weld within a distance joined, in its own reply and in its preview's."} ` |

#### Value pair 1: ` /$defs/WeldReply `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "What a Weld within a distance joined: `weld` in the reply of `form.prototype.topology` and\n`form.prototype.weld`, and of their previews. `points` points became `into` points.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "into": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "points": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "points",
    "into"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
