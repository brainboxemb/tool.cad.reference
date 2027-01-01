{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.measure.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.measure.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/body ` | **Not present** | `` {"description": "One body to measure, by name, instead of `bodies` (both together are refused). Not read\nwith `items`.", "type": ["string", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/MeasuredItems/properties/part_offsets ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PartOffsets"}, {"type": "null"}], "description": "Only for two faces on the same occurrence, alongside their world offsets."} ` |
| ` /$defs/PartOffsets ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/PartOffsets `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "Signed offsets in mm along a placed part's axes. Each offset uses the same\ntwo points, in the same order, as the corresponding world offset.",
  "properties": {
    "center_delta": {
      "description": "Centres or axes.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "delta": {
      "description": "Closest points.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "max_delta": {
      "description": "Farthest points.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "name": {
      "description": "The displayed name of the occurrence.",
      "type": "string"
    },
    "path": {
      "description": "The complete occurrence path from the assembly root.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "name"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
