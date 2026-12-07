{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "add_explode_view",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/add_explode_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/add_explode_view.json)

Exploded views

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/add_explode_view.json)

## Native command JSON Schema

Adds an explode view of an assembly component: steps that move occurrences apart along directions and/or turn them about axes, each after the earlier ones, with trail lines back to where they were. A view state: changes no placement, joint or timeline; one undo step that recomputes nothing. Result: name. Its reference: model\_reference \{"command": "add\_explode\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_explode_view" ` | Yes |  |  |
| ` component ` | ` string ` | No | The assembly component (uid or name); the root when left out |  |
| ` name ` | ` string ` | No | Its name, unique; default Explode\<n\> |  |
| ` steps ` | ` array ` of (` object `) | No | Its steps in order | default: ` [] ` |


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
    "cmd": "add_explode_view",
    "name": "Apart",
    "steps": [
      {
        "direction": "z",
        "distance": 40,
        "occurrences": [
          "Lid:1"
        ]
      },
      {
        "angle": 90,
        "axis": "x",
        "occurrences": [
          "Lid:1"
        ]
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds an explode view of an assembly component: steps that move occurrences apart along directions and/or turn them about axes, each after the earlier ones, with trail lines back to where they were. A view state: changes no placement, joint or timeline; one undo step that recomputes nothing. Result: name. Its reference: model_reference {\"command\": \"add_explode_view\"}.",
  "examples": [
    {
      "cmd": "add_explode_view",
      "name": "Apart",
      "steps": [
        {
          "direction": "z",
          "distance": 40,
          "occurrences": [
            "Lid:1"
          ]
        },
        {
          "angle": 90,
          "axis": "x",
          "occurrences": [
            "Lid:1"
          ]
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_explode_view"
    },
    "component": {
      "description": "The assembly component (uid or name); the root when left out",
      "type": "string"
    },
    "name": {
      "description": "Its name, unique; default Explode<n>",
      "type": "string"
    },
    "steps": {
      "default": [],
      "description": "Its steps in order",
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
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_explode_view",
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
| `add_explode_view` | `name` (the next free `Explode<n>` when left out), `component` (uid or name; the root when left out), `steps` (default none) | undo step `Add Explode1`; result `name`; refused: a name another view has, a component that places no components, a path not from the component, a value that is not a length or an angle |
