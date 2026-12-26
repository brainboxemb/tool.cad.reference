{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "selection.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-selection.delete.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/selection.delete.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/SelectionItems/items/anyOf ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/items/description ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/SelectionItems/items/anyOf `

**0.61.0**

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

**0.73.0**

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
      "name": {
        "type": "string"
      },
      "type": {
        "enum": [
          "joint_origin"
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
      "sketch": {
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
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

**0.61.0**

```json
"Delete what is selected, in one undo step: sketch entities (while sketching), timeline features\nand sketches (with the features that depend on them), construction planes and axes, bodies (a\nRemove feature from here on in the timeline), occurrences and components, canvases, point\nclouds and joints. `dry_run` reports what would go and what would fail without changing\nanything. Give something to delete in `items` or one of the lists; otherwise the call is\nrefused. With a drawing open, `items` may instead name its views, dimensions, balloons, notes\nand placed symbols (`{\"type\": \"drawing\", \"drawing\": id, \"object\": id}`), deleted apart from the model."
```

**0.73.0**

```json
"Delete what is selected, in one undo step: sketch entities (while sketching), timeline features\nand sketches (with the features that depend on them), construction planes and axes, bodies (a\nRemove feature from here on in the timeline), occurrences and components, canvases, point\nclouds and joints. `dry_run` reports what would go and what would fail without changing\nanything. Give something to delete in `items` or one of the lists; otherwise the call is\nrefused. With a drawing open, `items` may instead name its views, dimensions, balloons,\nnotes, tables, placed symbols and placed images (`{\"type\": \"drawing\", \"drawing\": id, \"object\": id}`),\ndeleted apart from the model."
```

#### Value pair 3: ` /properties/items/description `

**0.61.0**

```json
"What to delete, as selection items: `{\"type\": \"feature\", \"id\": 3}`, `{\"type\": \"body\",\n\"name\": \"Body1\"}`, `{\"type\": \"sketch_curve\", \"id\": \"c1\"}` and so on. At most 10000. Items\nthat can't be deleted (an origin plane, an edge or vertex, a profile outside the sketch\nbeing edited) are named in `skipped`."
```

**0.73.0**

```json
"What to delete, as selection items: `{\"type\": \"feature\", \"id\": 3}`, `{\"type\": \"body\",\n\"name\": \"Body1\"}`, `{\"type\": \"joint_origin\", \"name\": \"Seat\"}` and so on. At most 10000. Items\nthat can't be deleted (an origin plane, an edge or vertex, a profile outside the sketch\nbeing edited) are named in `skipped`."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/centre_circles ` | **Not present** | ` {"description": "A drawing's delete: the ids of the pitch circles that went, with their views or on their own.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/deleted_joint_origins ` | **Not present** | ` {"description": "The names of the named joint origins that went (or would go): the ones asked for, and\nthose on an occurrence deleted. Left out when none went.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/deleted_occurrences ` | See value pair 4 | See value pair 4 |
| ` /properties/tables ` | **Not present** | ` {"description": "A drawing's delete: the ids of the tables that went.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/tags ` | **Not present** | ` {"description": "A drawing's delete: the ids of the revision tags that went. A tag sits on its sheet, so only\nthose asked for go.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/weld_annotations ` | **Not present** | ` {"description": "A drawing's delete: the ids of the weld annotations that went, with their views or on their\nown.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/would_fail_joints ` | **Not present** | ` {"description": "The names of the joints and mates that solved before and cannot now (the face, edge or\norigin they hold would go or went). They stay in the design. Left out when none.", "items": {"type": "string"}, "type": "array"} ` |

#### Value pair 1: ` /$defs `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "DeletedOccurrence": {
    "description": "One occurrence a delete removed (or would remove).",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "Its name (`Bracket:2`).",
        "type": "string"
      },
      "occurrence": {
        "description": "The occurrence, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "occurrence",
      "name"
    ],
    "type": "object"
  }
}
```

#### Value pair 4: ` /properties/deleted_occurrences `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The occurrences that went (or would go): the ones asked for, alone while their component\nhas others, and those a deleted component took with it. Left out when none went.",
  "items": {
    "$ref": "#/$defs/DeletedOccurrence"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
