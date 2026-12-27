{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "annotation.zone — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-annotation.zone.html"
}

**Added** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.zone.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "OccurrencePath": {
        "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
        "items": {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 64,
        "minItems": 1,
        "type": "array"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `annotation.zone` takes.",
    "properties": {
      "frame": {
        "description": "The feature control frame.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "occurrence": {
        "anyOf": [
          {
            "$ref": "#/$defs/OccurrencePath"
          },
          {
            "type": "null"
          }
        ],
        "description": "One placement of the frame's component: the zone is given where that part stands. Default:\nwhere the frame's face stands."
      }
    },
    "required": [
      "frame"
    ],
    "title": "ZoneParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CoveredFace": {
        "description": "The face a zone is for.",
        "properties": {
          "body": {
            "type": "string"
          },
          "face": {
            "description": "Its persistent name, as `model.faces` gives it.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "path": {
            "description": "The occurrences its body is placed through, from the top.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "body",
          "face"
        ],
        "type": "object"
      },
      "MiddlePlane": {
        "description": "The plane halfway between a zone's two planes, in the design's frame.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "normal": {
            "description": "The face's unit normal, out of the material.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "point": {
            "description": "The middle (centroid) of the face's area, in mm.",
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
          "point",
          "normal"
        ],
        "type": "object"
      },
      "ZoneFreedom": {
        "description": "One thing of a zone the datums hold or leave free.",
        "oneOf": [
          {
            "const": "direction",
            "description": "Which way the zone faces, altogether.",
            "type": "string"
          },
          {
            "const": "angle",
            "description": "Only the zone's angle to the datum: it can still `turn` about the datum's normal.",
            "type": "string"
          },
          {
            "const": "turn",
            "description": "The turn about the datum's normal.",
            "type": "string"
          },
          {
            "const": "position",
            "description": "Where the zone lies along its normal.",
            "type": "string"
          }
        ]
      },
      "ZoneShapeWord": {
        "description": "The shape of a tolerance zone.",
        "oneOf": [
          {
            "const": "between_two_planes",
            "description": "Between two parallel planes.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `annotation.zone` returns. With the status `ok` it has every field that describes the zone;\nwith any other it has `why` and none of them.",
    "properties": {
      "angle_deg": {
        "description": "An angularity's: the angle between the face and its first datum, 0 to 90. It is the model's,\nas a frame saves none.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "covers": {
        "$ref": "#/$defs/CoveredFace"
      },
      "datums": {
        "description": "The datums the frame names, by letters, primary first.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "frame": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "free": {
        "description": "What they leave free.",
        "items": {
          "$ref": "#/$defs/ZoneFreedom"
        },
        "type": "array"
      },
      "held": {
        "description": "What the datums hold of the zone, empty without a datum.",
        "items": {
          "$ref": "#/$defs/ZoneFreedom"
        },
        "type": "array"
      },
      "middle": {
        "$ref": "#/$defs/MiddlePlane"
      },
      "shape": {
        "$ref": "#/$defs/ZoneShapeWord"
      },
      "status": {
        "description": "`ok`; `lost`, `ambiguous`, `suppressed`, `failed` or `unmeasurable` when its face or a datum\nisn't found as one flat face (`ambiguous` too when two datum features share a letter);\n`invalid` when the frame can't have a zone as it is; `not_yet` when a zone like it isn't\ndescribed yet.",
        "type": "string"
      },
      "why": {
        "description": "Why there is no zone.",
        "type": [
          "string",
          "null"
        ]
      },
      "width_mm": {
        "description": "The whole width in mm: half of it lies on each side of the middle plane.",
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "frame",
      "status",
      "datums"
    ],
    "title": "ZoneResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
