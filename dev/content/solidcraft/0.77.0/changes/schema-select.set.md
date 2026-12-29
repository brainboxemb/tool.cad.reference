{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "select.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-select.set.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/select.set.md)

## Input: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/SelectItem/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/SelectItem/anyOf `

**0.76.0**

```json
[
  {
    "description": "A body, by name.",
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "const": "body"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "A named joint origin, by its exact name.",
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "const": "joint_origin"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "required": [
          "index"
        ]
      },
      {
        "required": [
          "point"
        ]
      }
    ],
    "description": "A face of a body, by index or by a point on it (world mm, within Measure's pick tolerance).",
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
        "const": "face"
      }
    },
    "required": [
      "type",
      "body"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "required": [
          "index"
        ]
      },
      {
        "required": [
          "point"
        ]
      }
    ],
    "description": "An edge of a body, by index or by a point on it (world mm, within Measure's pick tolerance).",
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
        "const": "edge"
      }
    },
    "required": [
      "type",
      "body"
    ],
    "type": "object"
  },
  {
    "description": "A vertex of a body, at a point.",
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
        "const": "vertex"
      }
    },
    "required": [
      "type",
      "body",
      "point"
    ],
    "type": "object"
  },
  {
    "description": "The cut face of a body that a Section Analysis on show has at a point (world mm, on the plane): `plane` is the section plane's id. Not a face of the body: commands that change faces don't take it.",
    "properties": {
      "body": {
        "type": "string"
      },
      "plane": {
        "minimum": 1,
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
        "const": "cut_face"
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
    "description": "A placed component, by its path of occurrence ids.",
    "properties": {
      "path": {
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": {
        "const": "occurrence"
      }
    },
    "required": [
      "type",
      "path"
    ],
    "type": "object"
  },
  {
    "description": "A timeline feature, by id.",
    "properties": {
      "id": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "feature"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "description": "A curve of the active sketch, by id; `sketch` names the sketch it is in.",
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
        "const": "sketch_curve"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "description": "A point of the active sketch, by id; `sketch` names the sketch it is in.",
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
        "const": "sketch_point"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "description": "The midpoint of a line of the active sketch, by id.",
    "properties": {
      "id": {
        "type": "string"
      },
      "type": {
        "const": "sketch_midpoint"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "description": "A curve of another sketch.",
    "properties": {
      "id": {
        "type": "string"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "external_sketch_curve"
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
    "description": "A point of another sketch.",
    "properties": {
      "id": {
        "type": "string"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "external_sketch_point"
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
    "description": "A constraint or dimension of the active sketch, by id.",
    "properties": {
      "id": {
        "type": "string"
      },
      "type": {
        "const": "sketch_constraint"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "description": "A closed profile of a sketch, by sketch id and index.",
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
        "const": "profile"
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
    "description": "An origin plane (XY, XZ, YZ) or a construction plane, by name.",
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "const": "plane"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "A construction point, by feature name.",
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "const": "construction_point"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "An origin axis (X, Y, Z) or a construction axis, by name.",
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "const": "axis"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  }
]
```

**0.77.0**

```json
[
  {
    "description": "A body, by name.",
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "const": "body"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "A named joint origin, by its exact name.",
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "const": "joint_origin"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "required": [
          "index"
        ]
      },
      {
        "required": [
          "point"
        ]
      }
    ],
    "description": "A face of a body, by index or by a point on it (world mm, within Measure's pick tolerance).",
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
        "const": "face"
      }
    },
    "required": [
      "type",
      "body"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "required": [
          "index"
        ]
      },
      {
        "required": [
          "point"
        ]
      }
    ],
    "description": "An edge of a body, by index or by a point on it (world mm, within Measure's pick tolerance).",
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
        "const": "edge"
      }
    },
    "required": [
      "type",
      "body"
    ],
    "type": "object"
  },
  {
    "description": "A vertex of a body, at a point.",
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
        "const": "vertex"
      }
    },
    "required": [
      "type",
      "body",
      "point"
    ],
    "type": "object"
  },
  {
    "description": "The cut face of a body that a Section Analysis on show has at a point (world mm, on the plane): `plane` is the section plane's id. Not a face of the body: commands that change faces don't take it.",
    "properties": {
      "body": {
        "type": "string"
      },
      "plane": {
        "minimum": 1,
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
        "const": "cut_face"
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
    "description": "An edge around such a cut face, by a point on it: for measuring, not an edge of the body.",
    "properties": {
      "body": {
        "type": "string"
      },
      "plane": {
        "minimum": 1,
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
        "const": "cut_edge"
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
    "description": "A corner of such a cut face, at a point: for measuring, not a vertex of the body.",
    "properties": {
      "body": {
        "type": "string"
      },
      "plane": {
        "minimum": 1,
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
        "const": "cut_vertex"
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
    "description": "A placed component, by its path of occurrence ids.",
    "properties": {
      "path": {
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": {
        "const": "occurrence"
      }
    },
    "required": [
      "type",
      "path"
    ],
    "type": "object"
  },
  {
    "description": "A timeline feature, by id.",
    "properties": {
      "id": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "feature"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "description": "A curve of the active sketch, by id; `sketch` names the sketch it is in.",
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
        "const": "sketch_curve"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "description": "A point of the active sketch, by id; `sketch` names the sketch it is in.",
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
        "const": "sketch_point"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "description": "The midpoint of a line of the active sketch, by id.",
    "properties": {
      "id": {
        "type": "string"
      },
      "type": {
        "const": "sketch_midpoint"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "description": "A curve of another sketch.",
    "properties": {
      "id": {
        "type": "string"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "external_sketch_curve"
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
    "description": "A point of another sketch.",
    "properties": {
      "id": {
        "type": "string"
      },
      "sketch": {
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "external_sketch_point"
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
    "description": "A constraint or dimension of the active sketch, by id.",
    "properties": {
      "id": {
        "type": "string"
      },
      "type": {
        "const": "sketch_constraint"
      }
    },
    "required": [
      "type",
      "id"
    ],
    "type": "object"
  },
  {
    "description": "A closed profile of a sketch, by sketch id and index.",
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
        "const": "profile"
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
    "description": "An origin plane (XY, XZ, YZ) or a construction plane, by name.",
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "const": "plane"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "A construction point, by feature name.",
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "const": "construction_point"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  },
  {
    "description": "An origin axis (X, Y, Z) or a construction axis, by name.",
    "properties": {
      "name": {
        "type": "string"
      },
      "type": {
        "const": "axis"
      }
    },
    "required": [
      "type",
      "name"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
