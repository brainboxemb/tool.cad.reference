{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "frame.profile.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-frame.profile.insert.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/frame.profile.insert.md)

[Current command](../commands/frame.profile.insert.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CreatedIds/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ProfileOut/anyOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/ProfileSection/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SketchSolve/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 2: ` /$defs/ProfileOut/anyOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "corner_radius": {
        "type": "number"
      },
      "height": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "bar"
        ]
      },
      "width": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "width",
      "height"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "diameter": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "round_bar"
        ]
      }
    },
    "required": [
      "kind",
      "diameter"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "height": {
        "type": "number"
      },
      "inner_radius": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "rect_tube"
        ]
      },
      "outer_radius": {
        "type": "number"
      },
      "wall": {
        "type": "number"
      },
      "width": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "width",
      "height",
      "wall"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "diameter": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "round_tube"
        ]
      },
      "wall": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "diameter",
      "wall"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "height": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "angle"
        ]
      },
      "root_radius": {
        "type": "number"
      },
      "thickness": {
        "type": "number"
      },
      "toe_radius": {
        "type": "number"
      },
      "width": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "width",
      "height",
      "thickness"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "flange": {
        "type": "number"
      },
      "flange_slope": {
        "type": "number"
      },
      "height": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "channel"
        ]
      },
      "root_radius": {
        "type": "number"
      },
      "toe_radius": {
        "type": "number"
      },
      "web": {
        "type": "number"
      },
      "width": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "height",
      "width",
      "web",
      "flange"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "flange": {
        "type": "number"
      },
      "height": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "i_beam"
        ]
      },
      "root_radius": {
        "type": "number"
      },
      "web": {
        "type": "number"
      },
      "width": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "height",
      "width",
      "web",
      "flange"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "corner_radius": {
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "height": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "bar"
        ]
      },
      "width": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "width",
      "height"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "diameter": {
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "enum": [
          "round_bar"
        ]
      }
    },
    "required": [
      "kind",
      "diameter"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "height": {
        "type": "number"
      },
      "inner_radius": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "rect_tube"
        ]
      },
      "outer_radius": {
        "type": "number"
      },
      "wall": {
        "type": "number"
      },
      "width": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "width",
      "height",
      "wall"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "diameter": {
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "enum": [
          "round_tube"
        ]
      },
      "wall": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "diameter",
      "wall"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "height": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "angle"
        ]
      },
      "root_radius": {
        "type": "number"
      },
      "thickness": {
        "type": "number"
      },
      "toe_radius": {
        "type": "number"
      },
      "width": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "width",
      "height",
      "thickness"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "flange": {
        "type": "number"
      },
      "flange_slope": {
        "type": "number"
      },
      "height": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "channel"
        ]
      },
      "root_radius": {
        "type": "number"
      },
      "toe_radius": {
        "type": "number"
      },
      "web": {
        "type": "number"
      },
      "width": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "height",
      "width",
      "web",
      "flange"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "flange": {
        "type": "number"
      },
      "height": {
        "type": "number"
      },
      "kind": {
        "enum": [
          "i_beam"
        ]
      },
      "root_radius": {
        "type": "number"
      },
      "web": {
        "type": "number"
      },
      "width": {
        "type": "number"
      }
    },
    "required": [
      "kind",
      "height",
      "width",
      "web",
      "flange"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
