{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "selection.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-selection.delete.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/selection.delete.md)

## Input: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/SelectionItems/items/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/SelectionItems/items/anyOf `

**0.76.0**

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
      "body": {
        "type": "string"
      },
      "plane": {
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
          "cut_face"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "body",
      "plane",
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

**0.77.0**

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
      "body": {
        "type": "string"
      },
      "plane": {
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
          "cut_face"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "body",
      "plane",
      "point"
    ],
    "type": "object"
  },
  {
    "properties": {
      "body": {
        "type": "string"
      },
      "plane": {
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
          "cut_edge"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "body",
      "plane",
      "point"
    ],
    "type": "object"
  },
  {
    "properties": {
      "body": {
        "type": "string"
      },
      "plane": {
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
          "cut_vertex"
        ],
        "type": "string"
      }
    },
    "required": [
      "type",
      "body",
      "plane",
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

Native metadata comparison only; runtime compatibility is not verified.
