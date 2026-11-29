{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "appearance.paste — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-appearance.paste.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/appearance.paste.md)

[Current command](../commands/appearance.paste.md)

## Input: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

```json
{
  "$defs": {
    "FaceSpots": {
      "description": "Points in mm, one on each face: [x, y, z], or {\"point\": [x, y, z], \"body\": name} to say which body.",
      "items": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "properties": {
              "body": {
                "type": "string"
              },
              "point": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 10000,
      "type": "array"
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
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`appearance.paste` takes the targets of `appearance.assign` and no look of its own: it applies\nwhat `appearance.copy` put in the session's look clipboard. Naming a look here (`appearance`,\n`color`, `opacity`, `name` or `pbr`) is refused rather than dropped in silence, and the reply is\nthe same object `appearance.assign` answers with.",
  "properties": {
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bodies, by name (a placed copy's name, `KB (K:2)`, means the body it shows)."
    },
    "body": {
      "default": null,
      "description": "The body the `faces` points are on, for points that don't name one. Default: the\nnearest body with a face there.",
      "type": [
        "string",
        "null"
      ]
    },
    "components": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Components, by name or id, or a placement's name (`K:2`)."
    },
    "faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceSpots"
        },
        {
          "type": "null"
        }
      ],
      "description": "Faces, by a point on each, at most 10000."
    }
  },
  "title": "AppearancePasteParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

```json
{
  "$defs": {
    "FaceSpot": {
      "description": "A face with a look of its own: its body and the point on it the look was given at.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "`[x, y, z]` in mm.",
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
        "point"
      ],
      "type": "object"
    },
    "LookReply": {
      "description": "A look, as the appearance commands report it.",
      "properties": {
        "color": {
          "description": "`\"#rrggbb\"`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The library appearance's or recipe's name, or the look's label (`Custom` for a plain\ncolour).",
          "type": "string"
        },
        "opacity": {
          "description": "0 (clear) to 1 (opaque).",
          "format": "double",
          "type": "number"
        },
        "pbr": {
          "anyOf": [
            {
              "$ref": "#/$defs/PbrReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its opaque PBR response, when it has one."
        }
      },
      "required": [
        "name",
        "color",
        "opacity"
      ],
      "type": "object"
    },
    "PbrReply": {
      "description": "A look's PBR response, as the appearance commands report it.",
      "properties": {
        "dielectric_ior": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "metallic": {
          "format": "double",
          "type": "number"
        },
        "roughness": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "metallic",
        "roughness",
        "dielectric_ior"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `appearance.assign` returns: the targets, and the look they got (`null`: cleared).",
  "properties": {
    "appearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LookReply"
        },
        {
          "type": "null"
        }
      ]
    },
    "bodies": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "components": {
      "description": "The components, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "faces": {
      "items": {
        "$ref": "#/$defs/FaceSpot"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "bodies",
    "faces",
    "components",
    "appearance"
  ],
  "title": "AppearanceAssignResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
