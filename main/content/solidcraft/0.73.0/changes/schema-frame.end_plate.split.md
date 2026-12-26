{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "frame.end_plate.split — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-frame.end_plate.split.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.end_plate.split.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FeatureRef": {
        "description": "A feature by id (a whole number) or by name.",
        "minimum": 0,
        "type": [
          "integer",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "ends": {
        "description": "The numbers of the ends to move to the new type.",
        "items": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 256,
        "minItems": 1,
        "type": "array"
      },
      "feature": {
        "$ref": "#/$defs/FeatureRef"
      }
    },
    "required": [
      "feature",
      "ends"
    ],
    "title": "SplitParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `frame.end_plate.split` returns: the new Endplate Connector and its mark.",
    "properties": {
      "feature": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "mark": {
        "type": "string"
      },
      "would_fail": {
        "description": "The features that fail now because they used a moved plate's old name.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "feature",
      "mark",
      "would_fail"
    ],
    "title": "SplitResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
