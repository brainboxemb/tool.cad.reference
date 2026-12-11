{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "library.apply — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-library.apply.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/library.apply.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/result/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/result/anyOf `

**0.57.0**

```json
[
  {
    "description": "An appearance: what appearance.assign assigned it to, and the look.",
    "properties": {
      "appearance": {
        "description": "The look assigned: name, colour (`#rrggbb`), opacity and pbr when it has one.",
        "type": [
          "object",
          "null"
        ]
      },
      "bodies": {
        "description": "The bodies.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "components": {
        "description": "The components.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "faces": {
        "description": "The faces, each by its body and the point given.",
        "items": {
          "properties": {
            "body": {
              "type": "string"
            },
            "point": {
              "items": {
                "type": "number"
              },
              "type": "array"
            }
          },
          "type": "object"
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
    "type": "object"
  },
  {
    "description": "A physical material: its name in this design, whether one already there was reused, and the bodies it was assigned to.",
    "properties": {
      "bodies": {
        "description": "The bodies.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "material": {
        "type": "string"
      },
      "reused": {
        "type": "boolean"
      }
    },
    "required": [
      "material",
      "reused",
      "bodies"
    ],
    "type": "object"
  }
]
```

**0.61.0**

```json
[
  {
    "description": "An appearance: what appearance.assign assigned it to, and the look.",
    "properties": {
      "appearance": {
        "description": "The look assigned: name, colour (`#rrggbb`), opacity and pbr when it has one.",
        "type": [
          "object",
          "null"
        ]
      },
      "bodies": {
        "description": "The bodies.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "components": {
        "description": "The components, by id.",
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "faces": {
        "description": "The faces, each by its body and the point given.",
        "items": {
          "properties": {
            "body": {
              "type": "string"
            },
            "point": {
              "items": {
                "type": "number"
              },
              "type": "array"
            }
          },
          "type": "object"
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
    "type": "object"
  },
  {
    "description": "A physical material: its name in this design, whether one already there was reused, and the bodies it was assigned to.",
    "properties": {
      "bodies": {
        "description": "The bodies.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "material": {
        "type": "string"
      },
      "reused": {
        "type": "boolean"
      }
    },
    "required": [
      "material",
      "reused",
      "bodies"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
