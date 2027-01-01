{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_explode_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_explode_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_explode_view.json)

Exploded views \> Explode view commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_explode_view.json)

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
- ` axis ` — ` array ` of (` number `) \| ` string ` \| ` object `: The axis it turns them about; a vector alone turns about the moved parts' center: \[x, y, z\] in the view's component's coordinates, an axis of it ("x", "-y", "z"), or \{"vector": \[x, y, z\]\} or \{"occurrence": "\<path from the view's component\>", "geometry": \<an edge, an axis, a face, a plane, an origin axis\>\}, each with "flip": true for the other way; geometry follows edits of the design, and "toward": \[x, y, z\] sets flip so that it points that way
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
- ` id ` — ` integer `: In edit\_explode\_view's steps alone: which of the view's steps it is (explode\_views' id), so that the drawings that show it follow it; left out, a step that moves the same as before is that one; minimum: ` 1 `
- ` move ` — ` boolean `: In set: false takes the step's move away
- ` name ` — ` string `: Its own name; Step \<n\> when left out
- ` note ` — ` string `: What to do or watch when its parts are put in place, shown on its page of assembly instructions; at most 2000 characters, empty for none
- ` occurrences ` — ` array ` of (` string `): The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)
    - ` Array item ` — ` string `
- ` placed_bodies ` — ` array ` of (` object `): Single bodies of components placed below the view's that it moves, without the rest of their occurrence
    - ` Array item ` — ` object `
        - ` body ` — ` string ` (required in this object): The body, by uid or name
        - ` occurrence ` — ` string ` (required in this object): The occurrence that places it, a path from the view's component by uids or names (Arm:1)
- ` point ` — ` array ` of (` number `): The trails' reference point in the component's coordinates, assembled; each part's box center when left out; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` seconds ` — ` number `: Its time in the animation; 1 when left out; exclusiveMinimum: ` 0 `
- ` trails ` — ` boolean `: Trail lines from each moved part back to where the step found it; default: ` true `
- ` turn ` — ` boolean `: In set: false takes the step's turn away

### Structure: ` set `

- ` angle ` — ` number \| string `: How far it turns them about axis: a number in degrees, or text read as an expression with units and parameters ("40 mm", "gap \* 2", "90 deg")
- ` axis ` — ` array ` of (` number `) \| ` string ` \| ` object `: The axis it turns them about; a vector alone turns about the moved parts' center: \[x, y, z\] in the view's component's coordinates, an axis of it ("x", "-y", "z"), or \{"vector": \[x, y, z\]\} or \{"occurrence": "\<path from the view's component\>", "geometry": \<an edge, an axis, a face, a plane, an origin axis\>\}, each with "flip": true for the other way; geometry follows edits of the design, and "toward": \[x, y, z\] sets flip so that it points that way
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
- ` id ` — ` integer `: In edit\_explode\_view's steps alone: which of the view's steps it is (explode\_views' id), so that the drawings that show it follow it; left out, a step that moves the same as before is that one; minimum: ` 1 `
- ` move ` — ` boolean `: In set: false takes the step's move away
- ` name ` — ` string `: Its own name; Step \<n\> when left out
- ` note ` — ` string `: What to do or watch when its parts are put in place, shown on its page of assembly instructions; at most 2000 characters, empty for none
- ` occurrences ` — ` array ` of (` string `): The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)
    - ` Array item ` — ` string `
- ` placed_bodies ` — ` array ` of (` object `): Single bodies of components placed below the view's that it moves, without the rest of their occurrence
    - ` Array item ` — ` object `
        - ` body ` — ` string ` (required in this object): The body, by uid or name
        - ` occurrence ` — ` string ` (required in this object): The occurrence that places it, a path from the view's component by uids or names (Arm:1)
- ` point ` — ` array ` of (` number `): The trails' reference point in the component's coordinates, assembled; each part's box center when left out; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` seconds ` — ` number `: Its time in the animation; 1 when left out; exclusiveMinimum: ` 0 `
- ` trails ` — ` boolean `: Trail lines from each moved part back to where the step found it; default: ` true `
- ` turn ` — ` boolean `: In set: false takes the step's turn away

### Structure: ` steps `

- ` Array item ` — ` object `: A step
    - ` angle ` — ` number \| string `: How far it turns them about axis: a number in degrees, or text read as an expression with units and parameters ("40 mm", "gap \* 2", "90 deg")
    - ` axis ` — ` array ` of (` number `) \| ` string ` \| ` object `: The axis it turns them about; a vector alone turns about the moved parts' center: \[x, y, z\] in the view's component's coordinates, an axis of it ("x", "-y", "z"), or \{"vector": \[x, y, z\]\} or \{"occurrence": "\<path from the view's component\>", "geometry": \<an edge, an axis, a face, a plane, an origin axis\>\}, each with "flip": true for the other way; geometry follows edits of the design, and "toward": \[x, y, z\] sets flip so that it points that way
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
    - ` id ` — ` integer `: In edit\_explode\_view's steps alone: which of the view's steps it is (explode\_views' id), so that the drawings that show it follow it; left out, a step that moves the same as before is that one; minimum: ` 1 `
    - ` move ` — ` boolean `: In set: false takes the step's move away
    - ` name ` — ` string `: Its own name; Step \<n\> when left out
    - ` note ` — ` string `: What to do or watch when its parts are put in place, shown on its page of assembly instructions; at most 2000 characters, empty for none
    - ` occurrences ` — ` array ` of (` string `): The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)
        - ` Array item ` — ` string `
    - ` placed_bodies ` — ` array ` of (` object `): Single bodies of components placed below the view's that it moves, without the rest of their occurrence
        - ` Array item ` — ` object `
            - ` body ` — ` string ` (required in this object): The body, by uid or name
            - ` occurrence ` — ` string ` (required in this object): The occurrence that places it, a path from the view's component by uids or names (Arm:1)
    - ` point ` — ` array ` of (` number `): The trails' reference point in the component's coordinates, assembled; each part's box center when left out; minItems: ` 3 `; maxItems: ` 3 `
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
          "description": "The axis it turns them about; a vector alone turns about the moved parts' center: [x, y, z] in the view's component's coordinates, an axis of it (\"x\", \"-y\", \"z\"), or {\"vector\": [x, y, z]} or {\"occurrence\": \"<path from the view's component>\", \"geometry\": <an edge, an axis, a face, a plane, an origin axis>}, each with \"flip\": true for the other way; geometry follows edits of the design, and \"toward\": [x, y, z] sets flip so that it points that way"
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
        "id": {
          "description": "In edit_explode_view's steps alone: which of the view's steps it is (explode_views' id), so that the drawings that show it follow it; left out, a step that moves the same as before is that one",
          "minimum": 1,
          "type": "integer"
        },
        "move": {
          "description": "In set: false takes the step's move away",
          "type": "boolean"
        },
        "name": {
          "description": "Its own name; Step <n> when left out",
          "type": "string"
        },
        "note": {
          "description": "What to do or watch when its parts are put in place, shown on its page of assembly instructions; at most 2000 characters, empty for none",
          "type": "string"
        },
        "occurrences": {
          "description": "The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "placed_bodies": {
          "description": "Single bodies of components placed below the view's that it moves, without the rest of their occurrence",
          "items": {
            "additionalProperties": false,
            "properties": {
              "body": {
                "description": "The body, by uid or name",
                "type": "string"
              },
              "occurrence": {
                "description": "The occurrence that places it, a path from the view's component by uids or names (Arm:1)",
                "type": "string"
              }
            },
            "required": [
              "body",
              "occurrence"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "point": {
          "description": "The trails' reference point in the component's coordinates, assembled; each part's box center when left out",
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
          "description": "The axis it turns them about; a vector alone turns about the moved parts' center: [x, y, z] in the view's component's coordinates, an axis of it (\"x\", \"-y\", \"z\"), or {\"vector\": [x, y, z]} or {\"occurrence\": \"<path from the view's component>\", \"geometry\": <an edge, an axis, a face, a plane, an origin axis>}, each with \"flip\": true for the other way; geometry follows edits of the design, and \"toward\": [x, y, z] sets flip so that it points that way"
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
        "id": {
          "description": "In edit_explode_view's steps alone: which of the view's steps it is (explode_views' id), so that the drawings that show it follow it; left out, a step that moves the same as before is that one",
          "minimum": 1,
          "type": "integer"
        },
        "move": {
          "description": "In set: false takes the step's move away",
          "type": "boolean"
        },
        "name": {
          "description": "Its own name; Step <n> when left out",
          "type": "string"
        },
        "note": {
          "description": "What to do or watch when its parts are put in place, shown on its page of assembly instructions; at most 2000 characters, empty for none",
          "type": "string"
        },
        "occurrences": {
          "description": "The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "placed_bodies": {
          "description": "Single bodies of components placed below the view's that it moves, without the rest of their occurrence",
          "items": {
            "additionalProperties": false,
            "properties": {
              "body": {
                "description": "The body, by uid or name",
                "type": "string"
              },
              "occurrence": {
                "description": "The occurrence that places it, a path from the view's component by uids or names (Arm:1)",
                "type": "string"
              }
            },
            "required": [
              "body",
              "occurrence"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "point": {
          "description": "The trails' reference point in the component's coordinates, assembled; each part's box center when left out",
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
            "description": "The axis it turns them about; a vector alone turns about the moved parts' center: [x, y, z] in the view's component's coordinates, an axis of it (\"x\", \"-y\", \"z\"), or {\"vector\": [x, y, z]} or {\"occurrence\": \"<path from the view's component>\", \"geometry\": <an edge, an axis, a face, a plane, an origin axis>}, each with \"flip\": true for the other way; geometry follows edits of the design, and \"toward\": [x, y, z] sets flip so that it points that way"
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
          "id": {
            "description": "In edit_explode_view's steps alone: which of the view's steps it is (explode_views' id), so that the drawings that show it follow it; left out, a step that moves the same as before is that one",
            "minimum": 1,
            "type": "integer"
          },
          "move": {
            "description": "In set: false takes the step's move away",
            "type": "boolean"
          },
          "name": {
            "description": "Its own name; Step <n> when left out",
            "type": "string"
          },
          "note": {
            "description": "What to do or watch when its parts are put in place, shown on its page of assembly instructions; at most 2000 characters, empty for none",
            "type": "string"
          },
          "occurrences": {
            "description": "The occurrences it moves, paths from the view's component by uids or names (Arm:1/Pin:1)",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "placed_bodies": {
            "description": "Single bodies of components placed below the view's that it moves, without the rest of their occurrence",
            "items": {
              "additionalProperties": false,
              "properties": {
                "body": {
                  "description": "The body, by uid or name",
                  "type": "string"
                },
                "occurrence": {
                  "description": "The occurrence that places it, a path from the view's component by uids or names (Arm:1)",
                  "type": "string"
                }
              },
              "required": [
                "body",
                "occurrence"
              ],
              "type": "object"
            },
            "type": "array"
          },
          "point": {
            "description": "The trails' reference point in the component's coordinates, assembled; each part's box center when left out",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Exploded views > Explode view commands and queries

| Command | Fields | Result |
|---|---|---|
| `edit_explode_view` | `name` (required), and any of: `new_name`; `steps` (all, replacing them); `add_step` (a step) with `at` (an index from 0; the end when left out); `step` (an index) with `set` (what of it changes, the rest kept; `"move": false` and `"turn": false` take its move or turn away); `remove_step`; `move_step` with `to`; `trails` (every step's on or off) | `name`; one undo step `Edit Explode1` (`Rename Explode1` for a rename alone); nothing changed, no undo step. One change of the steps a command: two of `steps`, `step`, `add_step`, `remove_step` and `move_step` together are refused in words, as is an index the view has no step for |

### Exploded views > Explode view steps

A step, in commands, in the `explode_views` query and in the design file:

| Field | Meaning |
|---|---|
| `name` | its own name; left out, `Step <n>` |
| `note` | what to do or watch when its parts are put in place, at most 2000 characters: shown on the step's page of [assembly instructions](drawing-views.md#assembly-instructions); an empty one takes it away |
| `id` | which step it is, through every change of its name, place and motion: given by the document, never to another step of the view. In a command only in `edit_explode_view`'s `steps`: a step without one that moves the same as a step before is that step; one of no step of the view is refused |
| `occurrences` | the occurrences it moves, paths from the view's component (in commands by uids `O1/O4` or names `Arm:1/Pin:1`); what they place moves with them |
| `bodies` | bodies of the view's component itself it moves (in commands by uid or name) |
| `placed_bodies` | single bodies of components placed below the view's, moved without the rest of what their occurrence places: each `body` and `occurrence`, the path from the view's component that places it (in commands both by uid or name); what a step has when bodies it moved went into a component with others in it, or only some of the bodies that went were its, or a component took its parts in ([below](#explode-views-and-edits-of-the-design)) |
| `distance`, `direction` | how far it moves them, along what: a number (mm) or an expression (`40 mm`, `gap * 2`) read with the design's parameters |
| `angle`, `axis` | how far it turns them, about what: a number (degrees) or an expression (`90 deg`) |
| `trails` | trail lines (default on): from each moved part's reference point where the step found it to where it leaves it |
| `point` | the trails' reference point in the component's coordinates where the design has it assembled; left out, each part's bounding box centre |
| `seconds` | its time in the animation (default 1; more than 0) |

### Exploded views > Explode view commands and queries

```json
{"cmd": "add_explode_view", "name": "Apart",
 "steps": [{"occurrences": ["Lid:1"], "distance": 40, "direction": "z"},
           {"occurrences": ["Lid:1"], "angle": 90, "axis": "x"}]}
{"cmd": "edit_explode_view", "name": "Apart", "step": 0, "set": {"distance": "60 mm"}}
{"cmd": "edit_explode_view", "name": "Apart", "move_step": 1, "to": 0}
{"cmd": "auto_explode", "factor": 1.5}
```

- **Edits while a step's geometry is gone:** a step whose direction's or
  axis' occurrence, or a body it moves, is gone (deleted, or moved out of
  the view's component) does not stand in the way of the view's other
  edits: `edit_explode_view` (a new name, the trail lines, another step
  changed, added, moved or removed) and `auto_explode` with `append` are
  done, and the step keeps what it had.

### Exploded views > Exploded views in the file and the app

- Code: `core/model/src/explode.rs` (`ExplodeView`, `ExplodeStep`,
  `ExplodeAxis`), `core/model/src/document/explode.rs`
  (`Document::add_explode_view`, `edit_explode_view`,
  `delete_explode_view`, `explode_state`, `explode_placements`,
  `explode_frame` (both from one walk, the query's with `placements`),
  `auto_explode`, `explode_parent_placements`, `explode_body_motions`,
  `explode_motion`; `DocState::prune_explode_views`, called after every
  edit, `DocState::follow_explode_moved`, `follow_explode_into`,
  `follow_explode_destination` and `replace_explode_body`),
  `core/model-api/src/explode.rs`,
  `core/model-api/src/drawings.rs` (`exploded`, `with_trails`),
  `core/model-api/src/analysis.rs` (`shown_by`, Measure).
