{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "measurement.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-measurement.add.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/measurement.add.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "MeasurementItemKind": {
        "description": "The kind of thing a kept measurement measures.",
        "enum": [
          "face",
          "edge",
          "body"
        ],
        "type": "string"
      },
      "MeasurementPick": {
        "additionalProperties": false,
        "description": "A face, an edge or a whole body to measure.",
        "properties": {
          "at": {
            "$ref": "#/$defs/Point3",
            "description": "A point on the face or edge (mm), where the design shows it."
          },
          "body": {
            "description": "The body, as the design shows it (`model.info`): one placement of a component's body.",
            "type": "string"
          },
          "index": {
            "default": null,
            "description": "The face or edge by its index (`model.faces`, `model.edges`), in place of `at` or with it.\nOnly for this call: the design keeps the lasting name.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "type": {
            "$ref": "#/$defs/MeasurementItemKind"
          }
        },
        "required": [
          "type",
          "body"
        ],
        "type": "object"
      },
      "MeasurementValue": {
        "description": "What a kept measurement measures of its items, as `inspect.measure` gives it. Two items:\n`distance` (the closest), `center_distance` (between centres or axes), `max_distance` (the\nfarthest) and `angle`. One item: `diameter` and `radius` (a circle, an arc, a round face),\n`length` (an edge), `area` (a face), `volume` (a closed body) and `angle` (an arc's sweep).",
        "enum": [
          "distance",
          "center_distance",
          "max_distance",
          "angle",
          "diameter",
          "radius",
          "length",
          "area",
          "volume"
        ],
        "type": "string"
      },
      "Point3": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "z": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              }
            },
            "required": [
              "x",
              "y",
              "z"
            ],
            "type": "object"
          }
        ],
        "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Keep a measurement with the design. What is measured is saved, never the number:\n`measurement.list` measures it again in the design as it is then.",
    "properties": {
      "items": {
        "description": "The one or two things to measure.",
        "items": {
          "$ref": "#/$defs/MeasurementPick"
        },
        "maxItems": 2,
        "minItems": 1,
        "type": "array"
      },
      "name": {
        "default": null,
        "description": "Its name (1 to 128 characters). Default: what it measures and a number, such as `Distance 1`.",
        "type": [
          "string",
          "null"
        ]
      },
      "value": {
        "$ref": "#/$defs/MeasurementValue"
      }
    },
    "required": [
      "value",
      "items"
    ],
    "title": "MeasurementAddParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "MeasurementItem": {
        "description": "One thing a kept measurement measures.",
        "properties": {
          "at": {
            "description": "The point of the face or edge that was picked, or the nearest one now (mm), where the\ndesign shows it.",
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
          "body": {
            "description": "The body as the design shows it now; for one that is not there, its own name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "index": {
            "description": "The face or edge by its index now (`model.faces`, `model.edges`). Absent for a body, and\nfor one that is not there.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "name": {
            "description": "The lasting name of the face or edge.",
            "type": [
              "string",
              "null"
            ]
          },
          "occurrence": {
            "description": "The placement it is measured in: occurrence ids from the top. Absent at the design's root.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "state": {
            "$ref": "#/$defs/MeasurementState"
          },
          "type": {
            "description": "`face`, `edge` or `body`.",
            "type": "string"
          }
        },
        "required": [
          "type",
          "body",
          "state"
        ],
        "type": "object"
      },
      "MeasurementState": {
        "description": "Where a kept measurement, or one of its items, stands in the design now.",
        "oneOf": [
          {
            "const": "ok",
            "description": "Found and measured.",
            "type": "string"
          },
          {
            "const": "not_now",
            "description": "Not in the model now but still in the design: the history marker, a suppression or another\nconfiguration leaves it out. It comes back by itself.",
            "type": "string"
          },
          {
            "const": "lost",
            "description": "Deleted or replaced: nothing makes it any more.",
            "type": "string"
          },
          {
            "const": "unchecked",
            "description": "It is there but could not be measured.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A kept measurement measured now. Only one whose `state` is `ok` has a number, in the field its\nunit names; any other says `why` and never the number it had before.",
    "properties": {
      "deg": {
        "description": "An angle, in degrees.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "exact": {
        "description": "Whether the number was read off the exact shape (`false`: off the display mesh, so it is\nonly about right). A mesh body's triangles are its exact shape.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "from": {
        "description": "A distance: where it starts on the first item (mm).",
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
      "id": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "items": {
        "items": {
          "$ref": "#/$defs/MeasurementItem"
        },
        "type": "array"
      },
      "mm": {
        "description": "A distance, diameter, radius or length.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "mm2": {
        "description": "An area.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "mm3": {
        "description": "A volume.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "type": "string"
      },
      "state": {
        "$ref": "#/$defs/MeasurementState"
      },
      "to": {
        "description": "A distance: where it ends on the second item (mm).",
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
      "value": {
        "description": "What it measures, as `measurement.add` takes it.",
        "type": "string"
      },
      "why": {
        "description": "Why there is no number, in words that name no id.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "id",
      "name",
      "value",
      "state",
      "items"
    ],
    "title": "MeasurementRow",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
