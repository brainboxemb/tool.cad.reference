{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "solid.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-solid.move.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/solid.move.md)

[Current command](../commands/solid.move.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/GeoRef/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/GeoRef/anyOf `

**0.54.1**

```json
[
  {
    "properties": {
      "type": {
        "enum": [
          "point",
          "datum",
          "origin",
          "vertex",
          "edge",
          "face",
          "plane",
          "world",
          "axis",
          "construct_point",
          "sketch_point",
          "sketch_curve",
          "snap"
        ]
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "face": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "edge": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "edge"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "vertex"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "properties": {
          "point": {
            "type": "string"
          }
        },
        "required": [
          "point"
        ]
      },
      {
        "properties": {
          "curve": {
            "type": "string"
          }
        },
        "required": [
          "curve"
        ]
      }
    ],
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "sketch": {
        "$ref": "#/$defs/SketchRef"
      }
    },
    "required": [
      "sketch"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        }
      ]
    },
    "properties": {
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "point"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        }
      ]
    },
    "properties": {
      "plane": {
        "$ref": "#/$defs/Plane"
      }
    },
    "required": [
      "plane"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        },
        {
          "required": [
            "plane"
          ]
        }
      ]
    },
    "properties": {
      "axis": {
        "type": "string"
      }
    },
    "required": [
      "axis"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        },
        {
          "required": [
            "plane"
          ]
        }
      ]
    },
    "properties": {
      "construct_point": {
        "type": "string"
      }
    },
    "required": [
      "construct_point"
    ],
    "type": "object"
  },
  {
    "type": "string"
  }
]
```

**0.56.0**

```json
[
  {
    "properties": {
      "type": {
        "enum": [
          "point",
          "datum",
          "origin",
          "vertex",
          "edge",
          "face",
          "plane",
          "world",
          "axis",
          "construct_point",
          "sketch_point",
          "sketch_curve",
          "sketch_plane",
          "snap"
        ]
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "face": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "edge": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "edge"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "vertex"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "properties": {
          "point": {
            "type": "string"
          }
        },
        "required": [
          "point"
        ]
      },
      {
        "properties": {
          "curve": {
            "type": "string"
          }
        },
        "required": [
          "curve"
        ]
      }
    ],
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "sketch": {
        "$ref": "#/$defs/SketchRef"
      }
    },
    "required": [
      "sketch"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        }
      ]
    },
    "properties": {
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "point"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        }
      ]
    },
    "properties": {
      "plane": {
        "$ref": "#/$defs/Plane"
      }
    },
    "required": [
      "plane"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        },
        {
          "required": [
            "plane"
          ]
        }
      ]
    },
    "properties": {
      "axis": {
        "type": "string"
      }
    },
    "required": [
      "axis"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        },
        {
          "required": [
            "plane"
          ]
        }
      ]
    },
    "properties": {
      "construct_point": {
        "type": "string"
      }
    },
    "required": [
      "construct_point"
    ],
    "type": "object"
  },
  {
    "type": "string"
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/FeatureResult/properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |
| ` /anyOf ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /anyOf `

**0.54.1**

```json
[
  {
    "description": "What a feature command returns.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "changed_bodies": {
        "description": "Bodies that were there before and now have other geometry.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The new feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "features": {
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
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "ms": {
        "description": "How long the feature took to evaluate, in milliseconds.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "description": "The new feature's name.",
        "type": "string"
      },
      "notice": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureNotice"
          },
          {
            "type": "null"
          }
        ],
        "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
      },
      "occurrences": {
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
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "warning": {
        "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "feature",
      "name",
      "bodies",
      "created_bodies",
      "changed_bodies",
      "removed_bodies",
      "warning",
      "ms"
    ],
    "type": "object"
  },
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "occurrences"
    ],
    "type": "object"
  },
  {
    "properties": {
      "bodies": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureResult"
          },
          {
            "type": "null"
          }
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "placements": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "placements"
    ],
    "type": "object"
  }
]
```

**0.56.0**

```json
[
  {
    "description": "What a feature command returns.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "changed_bodies": {
        "description": "Bodies that were there before and now have other geometry.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The new feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "features": {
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
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "ms": {
        "description": "How long the feature took to evaluate, in milliseconds.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "description": "The new feature's name.",
        "type": "string"
      },
      "note": {
        "description": "An informational message when a hole's start moved to the first face.",
        "type": [
          "string",
          "null"
        ]
      },
      "notice": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureNotice"
          },
          {
            "type": "null"
          }
        ],
        "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
      },
      "occurrences": {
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
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "warning": {
        "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "feature",
      "name",
      "bodies",
      "created_bodies",
      "changed_bodies",
      "removed_bodies",
      "warning",
      "ms"
    ],
    "type": "object"
  },
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "occurrences"
    ],
    "type": "object"
  },
  {
    "properties": {
      "bodies": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureResult"
          },
          {
            "type": "null"
          }
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "placements": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "placements"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
