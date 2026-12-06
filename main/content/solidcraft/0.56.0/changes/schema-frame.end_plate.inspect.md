{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "frame.end_plate.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-frame.end_plate.inspect.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.end_plate.inspect.md)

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
      "feature": {
        "$ref": "#/$defs/FeatureRef"
      }
    },
    "required": [
      "feature"
    ],
    "title": "InspectParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "InspectCheck": {
        "description": "One line of the type's checks; `level`: ok, info, warn or err.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "level": {
            "type": "string"
          },
          "text": {
            "type": "string"
          }
        },
        "required": [
          "level",
          "text"
        ],
        "type": "object"
      },
      "InspectEnd": {
        "description": "One end of the type: its number and the end plate's body (none while the end is skipped).",
        "properties": {
          "body": {
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "number": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "number",
          "body"
        ],
        "type": "object"
      },
      "InspectFit": {
        "description": "A member end face that would fit the type and no Endplate Connector has yet: its body, face\nindex and a point on it, as a pick in the view gives them.",
        "properties": {
          "body": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "point": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "body",
          "index",
          "point"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `frame.end_plate.inspect` returns.",
    "properties": {
      "checks": {
        "items": {
          "$ref": "#/$defs/InspectCheck"
        },
        "type": "array"
      },
      "ends": {
        "items": {
          "$ref": "#/$defs/InspectEnd"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "fitting": {
        "description": "The member ends that would fit and are free (at most 256): the editor lights them.",
        "items": {
          "$ref": "#/$defs/InspectFit"
        },
        "type": "array"
      },
      "mark": {
        "type": "string"
      },
      "section": {
        "description": "The section on the end face in plate mm: the outline first, then its holes.",
        "items": {
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": "array"
        },
        "type": "array"
      },
      "variant": {
        "description": "The profile and the cut the type fits: `Rect Tube 40x40x3, square cut`.",
        "type": "string"
      }
    },
    "required": [
      "mark",
      "variant",
      "section",
      "ends",
      "checks",
      "fitting"
    ],
    "title": "InspectResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
