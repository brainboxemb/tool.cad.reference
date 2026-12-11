{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "weld.symbol.place — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-weld.symbol.place.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.symbol.place.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Move a weld's symbol in the 3D view: where its arrow lands along the weld's run and where the\nsymbol sits from it. What is left out stays as it is.",
    "properties": {
      "along": {
        "description": "Where the arrow lands, as a part of the run's length from its start, 0 to 1.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "id": {
        "description": "Weld identity returned by weld.create.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "offset": {
        "description": "The symbol's elbow from the arrow, mm, in the weld's own frame: along its run, toward the\nside the leader comes from, across both; it moves and turns with the parts.",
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
      "reset": {
        "description": "True: back to the default place (the arrow mid-run, the symbol beside it) before applying\n`offset` and `along`.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "id"
    ],
    "title": "WeldSymbolPlaceParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Where the symbol now sits; a field left out is at its default.",
    "properties": {
      "along": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "offset": {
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
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "id"
    ],
    "title": "WeldSymbolPlaced",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
