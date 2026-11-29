{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "selection.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-selection.delete.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/selection.delete.md)

[Current command](../commands/selection.delete.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/SelectionItems/items/anyOf ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/contents ` | **Not present** | `` {"description": "`delete`: a view in `items` also takes the views projected or cut from it, which are\notherwise refused, naming them. Read only for a drawing's objects.", "enum": ["delete"], "type": "string"} `` |

#### Value pair 1: ` /$defs/SelectionItems/items/anyOf `

**0.45.0**

```json
[
  {
    "properties": {
      "path": {
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": {
        "enum": [
          "occurrence"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "path"
    ],
    "type": "object"
  },
  {
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "enum": [
          "body"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "properties": {
      "body": {
        "type": "string"
      },
      "index": {
        "minimum": 0,
        "type": "integer"
      },
      "point": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "enum": [
          "edge"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "body",
      "index",
      "point"
    ],
    "type": "object"
  },
  {
    "properties": {
      "body": {
        "type": "string"
      },
      "index": {
        "minimum": 0,
        "type": "integer"
      },
      "point": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "enum": [
          "face"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "body",
      "index",
      "point"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "enum": [
          "feature"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "enum": [
          "sketch_curve"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "type": {
        "enum": [
          "sketch_point"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "type": {
        "enum": [
          "sketch_midpoint"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "enum": [
          "external_sketch_curve"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "sketch",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "enum": [
          "external_sketch_point"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "sketch",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "type": {
        "enum": [
          "sketch_constraint"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "index": {
        "minimum": 0,
        "type": "integer"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "enum": [
          "profile"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "sketch",
      "index"
    ],
    "type": "object"
  },
  {
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "enum": [
          "plane"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "enum": [
          "construction_point"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "enum": [
          "axis"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "properties": {
      "body": {
        "type": "string"
      },
      "point": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "enum": [
          "vertex"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "body",
      "point"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "properties": {
      "path": {
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": {
        "enum": [
          "occurrence"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "path"
    ],
    "type": "object"
  },
  {
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "enum": [
          "body"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "properties": {
      "body": {
        "type": "string"
      },
      "index": {
        "minimum": 0,
        "type": "integer"
      },
      "point": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "enum": [
          "edge"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "body",
      "index",
      "point"
    ],
    "type": "object"
  },
  {
    "properties": {
      "body": {
        "type": "string"
      },
      "index": {
        "minimum": 0,
        "type": "integer"
      },
      "point": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "enum": [
          "face"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "body",
      "index",
      "point"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "enum": [
          "feature"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "drawing": {
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "object": {
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "type": {
        "enum": [
          "drawing"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "drawing",
      "object"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "enum": [
          "sketch_curve"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "type": {
        "enum": [
          "sketch_point"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "type": {
        "enum": [
          "sketch_midpoint"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "enum": [
          "external_sketch_curve"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "sketch",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "enum": [
          "external_sketch_point"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "sketch",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "id": {
        "type": "string"
      },
      "type": {
        "enum": [
          "sketch_constraint"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "properties": {
      "index": {
        "minimum": 0,
        "type": "integer"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "enum": [
          "profile"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "sketch",
      "index"
    ],
    "type": "object"
  },
  {
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "enum": [
          "plane"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "enum": [
          "construction_point"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "enum": [
          "axis"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "properties": {
      "body": {
        "type": "string"
      },
      "point": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "enum": [
          "vertex"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "body",
      "point"
    ],
    "type": "object"
  }
]
```

#### Value pair 2: ` /description `

**0.45.0**

```json
"Delete what is selected, in one undo step: sketch entities (while sketching), timeline features\nand sketches (with the features that depend on them), construction planes and axes, bodies (a\nRemove feature from here on in the timeline), occurrences and components, canvases, point\nclouds and joints. `dry_run` reports what would go and what would fail without changing\nanything. Give something to delete in `items` or one of the lists; otherwise the call is\nrefused."
```

**0.48.1**

```json
"Delete what is selected, in one undo step: sketch entities (while sketching), timeline features\nand sketches (with the features that depend on them), construction planes and axes, bodies (a\nRemove feature from here on in the timeline), occurrences and components, canvases, point\nclouds and joints. `dry_run` reports what would go and what would fail without changing\nanything. Give something to delete in `items` or one of the lists; otherwise the call is\nrefused. With a drawing open, `items` may instead name its views, dimensions, balloons and\nnotes (`{\"type\": \"drawing\", \"drawing\": id, \"object\": id}`), deleted apart from the model."
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/balloons ` | **Not present** | ` {"description": "A drawing's delete: the ids of the balloons that went, with their views or on their own.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/dimensions ` | **Not present** | ` {"description": "A drawing's delete: the ids of the dimensions that went, with their views or on their own.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/fills ` | **Not present** | ` {"description": "A drawing's delete: the ids of the fills that went with their views.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/notes ` | **Not present** | ` {"description": "A drawing's delete: the ids of the notes that went, with their views or on their own.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/sketches ` | **Not present** | ` {"description": "A drawing's delete: the ids of the sketches that went with their views.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/views ` | **Not present** | ` {"description": "A drawing's delete: the ids of the views that went, asked for or with them.", "items": {"type": "string"}, "type": ["array", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
