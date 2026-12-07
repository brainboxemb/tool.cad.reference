{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "edit_explode_view",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/edit_explode_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/edit_explode_view.json)

Exploded views

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/edit_explode_view.json)

## Native command JSON Schema

Changes an explode view: renames it, replaces its steps, adds, changes, removes or moves one, or turns every step's trail lines on or off. Result: name. Its reference: model\_reference \{"command": "edit\_explode\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_explode_view" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The view |  |
| ` add_step ` | ` object ` | No | A step added |  |
| ` at ` | ` integer ` | No | Where add\_step goes (an index from 0); the end when left out | minimum: ` 0 ` |
| ` move_step ` | ` integer ` | No | The index of a step moved to to | minimum: ` 0 ` |
| ` new_name ` | ` string ` | No | Its new name |  |
| ` remove_step ` | ` integer ` | No | The index of a step removed | minimum: ` 0 ` |
| ` set ` | ` object ` | No | What of the step changes (what is left out stays) |  |
| ` step ` | ` integer ` | No | The index (from 0) of the step set changes | minimum: ` 0 ` |
| ` steps ` | ` array ` of (` object `) | No | Every step, replacing its own |  |
| ` to ` | ` integer ` | No | Where move\_step goes | minimum: ` 0 ` |
| ` trails ` | ` boolean ` | No | Every step's trail lines on or off |  |


### Structure: ` add_step `

- ` angle ` — ` number \| string `: How far it turns them about axis: a number in degrees, or text read as an expression with units and parameters ("40 mm", "gap \* 2", "90 deg")
- ` axis ` — ` array ` of (` number `) \| ` string ` \| ` object `: The axis it turns them about; a vector alone turns about the moved parts' centre: \[x, y, z\] in the view's component's coordinates, an axis of it ("x", "-y", "z"), or \{"vector": \[x, y, z\]\} or \{"occurrence": "\<path from the view's component\>", "geometry": \<an edge, an axis, a face, a plane, an origin axis\>\}, each with "flip": true for the other way; geometry follows edits of the design, and "toward": \[x, y, z\] sets flip so that it points that way
    - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` anyOf 2 ` — ` string `
    - ` anyOf 3 ` — ` object `
        - ` flip ` — ` boolean `
        - ` geometry ` — ` object `
        - ` occurrence ` — ` string `
        - ` toward ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` vector ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
- ` bodies ` — ` array ` of (` string `): Bodies of the view's component itself it moves, by uid or name
    - ` Array item ` — ` string `
- ` direction ` — ` array ` of (` number `) \| ` string ` \| ` object `: The direction it moves them in: \[x, y, z\] in the view's component's coordinates, an axis of it ("x", "-y", "z"), or \{"vector": \[x, y, z\]\} or \{"occurrence": "\<path from the view's component\>", "geometry": \<an edge, an axis, a face, a plane, an origin axis\>\}, each with "flip": true for the other way; geometry follows edits of the design, and "toward": \[x, y, z\] sets flip so that it points that way
    - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` anyOf 2 ` — ` string `
    - ` anyOf 3 ` — ` object `
        - ` flip ` — ` boolean `
        - ` geometry ` — ` object `
        - ` occurrence ` — ` string `
        - ` toward ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` vector ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
- ` distance ` — ` number \| string `: How far it moves them along direction: a number in mm, or text read as an expression with units and parameters ("40 mm", "gap \* 2", "90 deg")
- ` move ` — ` boolean `: In set: false takes the step's move away
- ` name ` — ` string `: Its own name; Step \<n\> when left out
- ` occurrences ` — ` array ` of (` string `): The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)
    - ` Array item ` — ` string `
- ` point ` — ` array ` of (` number `): The trails' reference point in the component's coordinates, assembled; each part's box centre when left out; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` seconds ` — ` number `: Its time in the animation; 1 when left out; exclusiveMinimum: ` 0 `
- ` trails ` — ` boolean `: Trail lines from each moved part back to where the step found it; default: ` true `
- ` turn ` — ` boolean `: In set: false takes the step's turn away

### Structure: ` set `

- ` angle ` — ` number \| string `: How far it turns them about axis: a number in degrees, or text read as an expression with units and parameters ("40 mm", "gap \* 2", "90 deg")
- ` axis ` — ` array ` of (` number `) \| ` string ` \| ` object `: The axis it turns them about; a vector alone turns about the moved parts' centre: \[x, y, z\] in the view's component's coordinates, an axis of it ("x", "-y", "z"), or \{"vector": \[x, y, z\]\} or \{"occurrence": "\<path from the view's component\>", "geometry": \<an edge, an axis, a face, a plane, an origin axis\>\}, each with "flip": true for the other way; geometry follows edits of the design, and "toward": \[x, y, z\] sets flip so that it points that way
    - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` anyOf 2 ` — ` string `
    - ` anyOf 3 ` — ` object `
        - ` flip ` — ` boolean `
        - ` geometry ` — ` object `
        - ` occurrence ` — ` string `
        - ` toward ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` vector ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
- ` bodies ` — ` array ` of (` string `): Bodies of the view's component itself it moves, by uid or name
    - ` Array item ` — ` string `
- ` direction ` — ` array ` of (` number `) \| ` string ` \| ` object `: The direction it moves them in: \[x, y, z\] in the view's component's coordinates, an axis of it ("x", "-y", "z"), or \{"vector": \[x, y, z\]\} or \{"occurrence": "\<path from the view's component\>", "geometry": \<an edge, an axis, a face, a plane, an origin axis\>\}, each with "flip": true for the other way; geometry follows edits of the design, and "toward": \[x, y, z\] sets flip so that it points that way
    - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` anyOf 2 ` — ` string `
    - ` anyOf 3 ` — ` object `
        - ` flip ` — ` boolean `
        - ` geometry ` — ` object `
        - ` occurrence ` — ` string `
        - ` toward ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` vector ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
- ` distance ` — ` number \| string `: How far it moves them along direction: a number in mm, or text read as an expression with units and parameters ("40 mm", "gap \* 2", "90 deg")
- ` move ` — ` boolean `: In set: false takes the step's move away
- ` name ` — ` string `: Its own name; Step \<n\> when left out
- ` occurrences ` — ` array ` of (` string `): The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)
    - ` Array item ` — ` string `
- ` point ` — ` array ` of (` number `): The trails' reference point in the component's coordinates, assembled; each part's box centre when left out; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` seconds ` — ` number `: Its time in the animation; 1 when left out; exclusiveMinimum: ` 0 `
- ` trails ` — ` boolean `: Trail lines from each moved part back to where the step found it; default: ` true `
- ` turn ` — ` boolean `: In set: false takes the step's turn away

### Structure: ` steps `

- ` Array item ` — ` object `: A step
    - ` angle ` — ` number \| string `: How far it turns them about axis: a number in degrees, or text read as an expression with units and parameters ("40 mm", "gap \* 2", "90 deg")
    - ` axis ` — ` array ` of (` number `) \| ` string ` \| ` object `: The axis it turns them about; a vector alone turns about the moved parts' centre: \[x, y, z\] in the view's component's coordinates, an axis of it ("x", "-y", "z"), or \{"vector": \[x, y, z\]\} or \{"occurrence": "\<path from the view's component\>", "geometry": \<an edge, an axis, a face, a plane, an origin axis\>\}, each with "flip": true for the other way; geometry follows edits of the design, and "toward": \[x, y, z\] sets flip so that it points that way
        - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` anyOf 2 ` — ` string `
        - ` anyOf 3 ` — ` object `
            - ` flip ` — ` boolean `
            - ` geometry ` — ` object `
            - ` occurrence ` — ` string `
            - ` toward ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` vector ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
    - ` bodies ` — ` array ` of (` string `): Bodies of the view's component itself it moves, by uid or name
        - ` Array item ` — ` string `
    - ` direction ` — ` array ` of (` number `) \| ` string ` \| ` object `: The direction it moves them in: \[x, y, z\] in the view's component's coordinates, an axis of it ("x", "-y", "z"), or \{"vector": \[x, y, z\]\} or \{"occurrence": "\<path from the view's component\>", "geometry": \<an edge, an axis, a face, a plane, an origin axis\>\}, each with "flip": true for the other way; geometry follows edits of the design, and "toward": \[x, y, z\] sets flip so that it points that way
        - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` anyOf 2 ` — ` string `
        - ` anyOf 3 ` — ` object `
            - ` flip ` — ` boolean `
            - ` geometry ` — ` object `
            - ` occurrence ` — ` string `
            - ` toward ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` vector ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
    - ` distance ` — ` number \| string `: How far it moves them along direction: a number in mm, or text read as an expression with units and parameters ("40 mm", "gap \* 2", "90 deg")
    - ` move ` — ` boolean `: In set: false takes the step's move away
    - ` name ` — ` string `: Its own name; Step \<n\> when left out
    - ` occurrences ` — ` array ` of (` string `): The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)
        - ` Array item ` — ` string `
    - ` point ` — ` array ` of (` number `): The trails' reference point in the component's coordinates, assembled; each part's box centre when left out; minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` seconds ` — ` number `: Its time in the animation; 1 when left out; exclusiveMinimum: ` 0 `
    - ` trails ` — ` boolean `: Trail lines from each moved part back to where the step found it; default: ` true `
    - ` turn ` — ` boolean `: In set: false takes the step's turn away

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_explode_view",
    "name": "Apart",
    "set": {
      "distance": "60 mm"
    },
    "step": 0
  },
  {
    "cmd": "edit_explode_view",
    "move_step": 1,
    "name": "Apart",
    "to": 0
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes an explode view: renames it, replaces its steps, adds, changes, removes or moves one, or turns every step's trail lines on or off. Result: name. Its reference: model_reference {\"command\": \"edit_explode_view\"}.",
  "examples": [
    {
      "cmd": "edit_explode_view",
      "name": "Apart",
      "set": {
        "distance": "60 mm"
      },
      "step": 0
    },
    {
      "cmd": "edit_explode_view",
      "move_step": 1,
      "name": "Apart",
      "to": 0
    }
  ],
  "properties": {
    "add_step": {
      "additionalProperties": false,
      "description": "A step added",
      "properties": {
        "angle": {
          "description": "How far it turns them about axis: a number in degrees, or text read as an expression with units and parameters (\"40 mm\", \"gap * 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "axis": {
          "anyOf": [
            {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            {
              "type": "string"
            },
            {
              "additionalProperties": false,
              "properties": {
                "flip": {
                  "type": "boolean"
                },
                "geometry": {
                  "type": "object"
                },
                "occurrence": {
                  "type": "string"
                },
                "toward": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                },
                "vector": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "type": "object"
            }
          ],
          "description": "The axis it turns them about; a vector alone turns about the moved parts' centre: [x, y, z] in the view's component's coordinates, an axis of it (\"x\", \"-y\", \"z\"), or {\"vector\": [x, y, z]} or {\"occurrence\": \"<path from the view's component>\", \"geometry\": <an edge, an axis, a face, a plane, an origin axis>}, each with \"flip\": true for the other way; geometry follows edits of the design, and \"toward\": [x, y, z] sets flip so that it points that way"
        },
        "bodies": {
          "description": "Bodies of the view's component itself it moves, by uid or name",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "direction": {
          "anyOf": [
            {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            {
              "type": "string"
            },
            {
              "additionalProperties": false,
              "properties": {
                "flip": {
                  "type": "boolean"
                },
                "geometry": {
                  "type": "object"
                },
                "occurrence": {
                  "type": "string"
                },
                "toward": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                },
                "vector": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "type": "object"
            }
          ],
          "description": "The direction it moves them in: [x, y, z] in the view's component's coordinates, an axis of it (\"x\", \"-y\", \"z\"), or {\"vector\": [x, y, z]} or {\"occurrence\": \"<path from the view's component>\", \"geometry\": <an edge, an axis, a face, a plane, an origin axis>}, each with \"flip\": true for the other way; geometry follows edits of the design, and \"toward\": [x, y, z] sets flip so that it points that way"
        },
        "distance": {
          "description": "How far it moves them along direction: a number in mm, or text read as an expression with units and parameters (\"40 mm\", \"gap * 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "move": {
          "description": "In set: false takes the step's move away",
          "type": "boolean"
        },
        "name": {
          "description": "Its own name; Step <n> when left out",
          "type": "string"
        },
        "occurrences": {
          "description": "The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "point": {
          "description": "The trails' reference point in the component's coordinates, assembled; each part's box centre when left out",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "seconds": {
          "description": "Its time in the animation; 1 when left out",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "trails": {
          "default": true,
          "description": "Trail lines from each moved part back to where the step found it",
          "type": "boolean"
        },
        "turn": {
          "description": "In set: false takes the step's turn away",
          "type": "boolean"
        }
      },
      "type": "object"
    },
    "at": {
      "description": "Where add_step goes (an index from 0); the end when left out",
      "minimum": 0,
      "type": "integer"
    },
    "cmd": {
      "const": "edit_explode_view"
    },
    "move_step": {
      "description": "The index of a step moved to to",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "The view",
      "type": "string"
    },
    "new_name": {
      "description": "Its new name",
      "type": "string"
    },
    "remove_step": {
      "description": "The index of a step removed",
      "minimum": 0,
      "type": "integer"
    },
    "set": {
      "additionalProperties": false,
      "description": "What of the step changes (what is left out stays)",
      "properties": {
        "angle": {
          "description": "How far it turns them about axis: a number in degrees, or text read as an expression with units and parameters (\"40 mm\", \"gap * 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "axis": {
          "anyOf": [
            {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            {
              "type": "string"
            },
            {
              "additionalProperties": false,
              "properties": {
                "flip": {
                  "type": "boolean"
                },
                "geometry": {
                  "type": "object"
                },
                "occurrence": {
                  "type": "string"
                },
                "toward": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                },
                "vector": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "type": "object"
            }
          ],
          "description": "The axis it turns them about; a vector alone turns about the moved parts' centre: [x, y, z] in the view's component's coordinates, an axis of it (\"x\", \"-y\", \"z\"), or {\"vector\": [x, y, z]} or {\"occurrence\": \"<path from the view's component>\", \"geometry\": <an edge, an axis, a face, a plane, an origin axis>}, each with \"flip\": true for the other way; geometry follows edits of the design, and \"toward\": [x, y, z] sets flip so that it points that way"
        },
        "bodies": {
          "description": "Bodies of the view's component itself it moves, by uid or name",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "direction": {
          "anyOf": [
            {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            {
              "type": "string"
            },
            {
              "additionalProperties": false,
              "properties": {
                "flip": {
                  "type": "boolean"
                },
                "geometry": {
                  "type": "object"
                },
                "occurrence": {
                  "type": "string"
                },
                "toward": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                },
                "vector": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "type": "object"
            }
          ],
          "description": "The direction it moves them in: [x, y, z] in the view's component's coordinates, an axis of it (\"x\", \"-y\", \"z\"), or {\"vector\": [x, y, z]} or {\"occurrence\": \"<path from the view's component>\", \"geometry\": <an edge, an axis, a face, a plane, an origin axis>}, each with \"flip\": true for the other way; geometry follows edits of the design, and \"toward\": [x, y, z] sets flip so that it points that way"
        },
        "distance": {
          "description": "How far it moves them along direction: a number in mm, or text read as an expression with units and parameters (\"40 mm\", \"gap * 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "move": {
          "description": "In set: false takes the step's move away",
          "type": "boolean"
        },
        "name": {
          "description": "Its own name; Step <n> when left out",
          "type": "string"
        },
        "occurrences": {
          "description": "The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "point": {
          "description": "The trails' reference point in the component's coordinates, assembled; each part's box centre when left out",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "seconds": {
          "description": "Its time in the animation; 1 when left out",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "trails": {
          "default": true,
          "description": "Trail lines from each moved part back to where the step found it",
          "type": "boolean"
        },
        "turn": {
          "description": "In set: false takes the step's turn away",
          "type": "boolean"
        }
      },
      "type": "object"
    },
    "step": {
      "description": "The index (from 0) of the step set changes",
      "minimum": 0,
      "type": "integer"
    },
    "steps": {
      "description": "Every step, replacing its own",
      "items": {
        "additionalProperties": false,
        "description": "A step",
        "properties": {
          "angle": {
            "description": "How far it turns them about axis: a number in degrees, or text read as an expression with units and parameters (\"40 mm\", \"gap * 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          },
          "axis": {
            "anyOf": [
              {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              {
                "type": "string"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "flip": {
                    "type": "boolean"
                  },
                  "geometry": {
                    "type": "object"
                  },
                  "occurrence": {
                    "type": "string"
                  },
                  "toward": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  },
                  "vector": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  }
                },
                "type": "object"
              }
            ],
            "description": "The axis it turns them about; a vector alone turns about the moved parts' centre: [x, y, z] in the view's component's coordinates, an axis of it (\"x\", \"-y\", \"z\"), or {\"vector\": [x, y, z]} or {\"occurrence\": \"<path from the view's component>\", \"geometry\": <an edge, an axis, a face, a plane, an origin axis>}, each with \"flip\": true for the other way; geometry follows edits of the design, and \"toward\": [x, y, z] sets flip so that it points that way"
          },
          "bodies": {
            "description": "Bodies of the view's component itself it moves, by uid or name",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "direction": {
            "anyOf": [
              {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              {
                "type": "string"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "flip": {
                    "type": "boolean"
                  },
                  "geometry": {
                    "type": "object"
                  },
                  "occurrence": {
                    "type": "string"
                  },
                  "toward": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  },
                  "vector": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  }
                },
                "type": "object"
              }
            ],
            "description": "The direction it moves them in: [x, y, z] in the view's component's coordinates, an axis of it (\"x\", \"-y\", \"z\"), or {\"vector\": [x, y, z]} or {\"occurrence\": \"<path from the view's component>\", \"geometry\": <an edge, an axis, a face, a plane, an origin axis>}, each with \"flip\": true for the other way; geometry follows edits of the design, and \"toward\": [x, y, z] sets flip so that it points that way"
          },
          "distance": {
            "description": "How far it moves them along direction: a number in mm, or text read as an expression with units and parameters (\"40 mm\", \"gap * 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          },
          "move": {
            "description": "In set: false takes the step's move away",
            "type": "boolean"
          },
          "name": {
            "description": "Its own name; Step <n> when left out",
            "type": "string"
          },
          "occurrences": {
            "description": "The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "point": {
            "description": "The trails' reference point in the component's coordinates, assembled; each part's box centre when left out",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "seconds": {
            "description": "Its time in the animation; 1 when left out",
            "exclusiveMinimum": 0,
            "type": "number"
          },
          "trails": {
            "default": true,
            "description": "Trail lines from each moved part back to where the step found it",
            "type": "boolean"
          },
          "turn": {
            "description": "In set: false takes the step's turn away",
            "type": "boolean"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "to": {
      "description": "Where move_step goes",
      "minimum": 0,
      "type": "integer"
    },
    "trails": {
      "description": "Every step's trail lines on or off",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "edit_explode_view",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Exploded views

| Command | Fields | Effect |
|---|---|---|
| `edit_explode_view` | `name`, and any of: `new_name`; `steps` (all, replacing them); `add_step` (a step) with `at` (an index from 0; the end when left out); `step` (an index) with `set` (what of it changes, the rest kept; `"move": false` and `"turn": false` take its move or turn away); `remove_step`; `move_step` with `to`; `trails` (every step's on or off). One change of the steps a command: two of `steps`, `step`, `add_step`, `remove_step` and `move_step` together are refused in words, as is an index the view has no step for (mitcad#2527) | one undo step `Edit Explode1` (`Rename Explode1` for a rename alone); nothing changed, no undo step; result `name` |

## Exploded views

In the application: Explode (the Assemble group) and the Browser's
Exploded Views folder (app/COMMANDS.md "Exploded views"). Code:
`core/model/src/explode.rs` (`ExplodeView`, `ExplodeStep`,
`ExplodeAxis`), `core/model/src/document/explode.rs`
(`Document::add_explode_view`, `edit_explode_view`,
`delete_explode_view`, `explode_state`, `explode_placements`,
`auto_explode`, `explode_parent_placements`, `explode_body_motions`,
`explode_motion`; `DocState::prune_explode_views`, called after every
edit, `DocState::follow_explode_moved`, `follow_explode_into` and
`follow_explode_destination`),
`core/model-api/src/explode.rs`, `core/model-api/src/drawings.rs`
(`exploded`, `with_trails`), `core/model-api/src/analysis.rs`
(`shown_by`, Measure). Tests: `core.model.joints`
(`core/model-tests/joints/src/explode_tests.rs`,
`explode_follow_2328_tests.rs`, `explode_destination_2572_tests.rs`),
`core.model.files-formats`
(`core/model-tests/files-formats/src/usdz_explode_2328_tests.rs`),
`core.model.drawing`
(`core/model-tests/drawing/src/explode_view_tests.rs`), the UI tests
`tools/ui-explode-view-test.sh`, `app.ui-windows-explode-view` and
`app.ui-macos-explode-view`.
