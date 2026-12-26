{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.dimension — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.dimension.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.dimension.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FarEntities ` | **Not present** | ` {"items": {"anyOf": [{"type": "string"}, {"properties": {"body": {"type": "string"}, "edge": {"$ref": "#/$defs/Point3"}}, "required": ["edge"], "type": "object"}]}, "type": "array"} ` |
| ` /properties/far/$ref ` | **Not present** | ` "#/$defs/FarEntities" ` |
| ` /properties/far/description ` | See value pair 3 | See value pair 3 |
| ` /properties/far/items ` | ` {"type": "string"} ` | **Not present** |
| ` /properties/far/type ` | ` "array" ` | **Not present** |
| ` /properties/text_offset ` | See value pair 6 | See value pair 6 |

#### Value pair 3: ` /properties/far/description `

**0.61.0**

```json
"Ids from `entities` of circles or arcs to measure to their far edge, the side that faces\naway from the other entity (#26202): from a line, the distance to the far edge; between\ntwo circles, the far edge of each one named (both: the overall extent); a slot's two caps\nboth named: the slot's overall length. Default: none, the near edges."
```

**0.73.0**

```json
"Entries of `entities` that are circles or arcs (ids, or a model's circular edge written as\n`entities` writes it) to measure to their far edge, the side that faces\naway from the other entity (#26202): from a line, the distance to the far edge; between\ntwo circles, the far edge of each one named (both: the overall extent); a slot's two caps\nboth named: the slot's overall length. Default: none, the near edges."
```

#### Value pair 6: ` /properties/text_offset `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "$ref": "#/$defs/Point2",
  "description": "Where the dimension's text goes in the form the dimension stores it, relative to the\ndimension (as the Dimension tool's automatic placement sends it): kept as given, so it\nholds when a first dimension scales the sketch. `text_at` still chooses what is measured."
}
```

Native metadata comparison only; runtime compatibility is not verified.
