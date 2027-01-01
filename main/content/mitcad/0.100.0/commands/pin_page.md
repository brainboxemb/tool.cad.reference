{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "pin_page",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/pin_page.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/pin_page.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/pin_page.json)

## Native command JSON Schema

Pins a page to the model, or takes its pin away with a null target. Result: changed. Its reference: model\_reference \{"command": "pin\_page"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "pin_page" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The page (N3), as the notebook query lists it | minLength: ` 1 ` |
| ` target ` | ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` null ` | Yes | A component or an item of the model with a place; null: no pin |  |
| ` shows ` | ` string ` | No | What the pin shows; default first\_lines | enum: ` ["first_lines", "title", "pin"] ` |


### Structure: ` target `

- ` anyOf 1 ` — ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `: What it is about, as the link\_items query gives an item's target
    - ` oneOf 1 ` — ` object `
        - ` item ` — ` object ` (required in this object): What the comment is pinned to: \{"feature"\}, \{"body"\} with face, edge or vertex, \{"sketch"\} with curve, point, constraint or dimension, \{"parameter"\}, \{"at": \[x, y, z\]\} (mm in its component's coordinates) with component, \{"cam\_setup"\}, \{"cam\_operation"\} or \{"cam\_pattern"\} with an id, or \{"design": true\} (the whole design, also an empty one); occurrence places a body or a point's component
            - ` at ` — ` array ` of (` number `): A free point, mm; minItems: ` 3 `; maxItems: ` 3 `
                - Further nesting: see exact JSON Schema.
            - ` body ` — ` string `: A body (F2.b0)
            - ` cam_operation ` — ` integer `: A CAM operation, by its id, alone; minimum: ` 1 `
            - ` cam_pattern ` — ` integer `: A toolpath pattern, by the id of one of its operations, alone; minimum: ` 1 `
            - ` cam_setup ` — ` integer `: A CAM setup, by its id, alone; minimum: ` 1 `
            - ` component ` — ` string \| null `: The component a free point is in; left out, "" or null: the root
            - ` constraint ` — ` string `: A sketch's constraint (k\<n\>)
            - ` curve ` — ` string `: A sketch's curve (c\<n\>)
            - ` design ` — ` true `: The whole design, alone: no place, never orphaned
            - ` dimension ` — ` string `: A sketch's dimension (k\<n\>)
            - ` edge ` — ` string `: An edge of the body, by its name
            - ` face ` — ` string `: A face of the body, by its name
            - ` feature ` — ` string `: A feature (F3)
            - ` occurrence ` — ` string `: The occurrence that places the body or the point's component (O1/O4); "" the root's
            - ` parameter ` — ` string `: A parameter, by its name
            - ` point ` — ` string `: A sketch's point (p\<n\>)
            - ` sketch ` — ` string `: A sketch (its uid), with one of curve, point, constraint and dimension
            - ` vertex ` — ` string `: A vertex of the body, by its name
    - ` oneOf 2 ` — ` object `
        - ` component ` — ` string ` (required in this object): A component (C2)
    - ` oneOf 3 ` — ` object `
        - ` annotation ` — ` integer ` (required in this object): An annotation's number; minimum: ` 1 `
    - ` oneOf 4 ` — ` object `
        - ` place ` — ` integer ` (required in this object): A Named Place's number: 2 for P2; minimum: ` 1 `
    - ` oneOf 5 ` — ` object `
        - ` todo ` — ` integer ` (required in this object): A to-do's number: 3 for C3; minimum: ` 1 `
    - ` oneOf 6 ` — ` object `
        - ` page ` — ` integer ` (required in this object): A page's number: 1 for N1; minimum: ` 1 `
    - ` oneOf 7 ` — ` object `
        - ` file ` — ` integer ` (required in this object): A file's number: 1 for F1; minimum: ` 1 `
    - ` oneOf 8 ` — ` object `
        - ` drawing ` — ` not specified ` (required in this object): A drawing's id
- ` anyOf 2 ` — ` null `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "pin_page",
    "id": "N1",
    "shows": "title",
    "target": {
      "item": {
        "feature": "F3"
      }
    }
  },
  {
    "cmd": "pin_page",
    "id": "N1",
    "target": null
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pins a page to the model, or takes its pin away with a null target. Result: changed. Its reference: model_reference {\"command\": \"pin_page\"}.",
  "examples": [
    {
      "cmd": "pin_page",
      "id": "N1",
      "shows": "title",
      "target": {
        "item": {
          "feature": "F3"
        }
      }
    },
    {
      "cmd": "pin_page",
      "id": "N1",
      "target": null
    }
  ],
  "properties": {
    "cmd": {
      "const": "pin_page"
    },
    "id": {
      "description": "The page (N3), as the notebook query lists it",
      "minLength": 1,
      "type": "string"
    },
    "shows": {
      "description": "What the pin shows; default first_lines",
      "enum": [
        "first_lines",
        "title",
        "pin"
      ],
      "type": "string"
    },
    "target": {
      "anyOf": [
        {
          "description": "What it is about, as the link_items query gives an item's target",
          "oneOf": [
            {
              "additionalProperties": false,
              "properties": {
                "item": {
                  "additionalProperties": false,
                  "description": "What the comment is pinned to: {\"feature\"}, {\"body\"} with face, edge or vertex, {\"sketch\"} with curve, point, constraint or dimension, {\"parameter\"}, {\"at\": [x, y, z]} (mm in its component's coordinates) with component, {\"cam_setup\"}, {\"cam_operation\"} or {\"cam_pattern\"} with an id, or {\"design\": true} (the whole design, also an empty one); occurrence places a body or a point's component",
                  "properties": {
                    "at": {
                      "description": "A free point, mm",
                      "items": {
                        "type": "number"
                      },
                      "maxItems": 3,
                      "minItems": 3,
                      "type": "array"
                    },
                    "body": {
                      "description": "A body (F2.b0)",
                      "type": "string"
                    },
                    "cam_operation": {
                      "description": "A CAM operation, by its id, alone",
                      "minimum": 1,
                      "type": "integer"
                    },
                    "cam_pattern": {
                      "description": "A toolpath pattern, by the id of one of its operations, alone",
                      "minimum": 1,
                      "type": "integer"
                    },
                    "cam_setup": {
                      "description": "A CAM setup, by its id, alone",
                      "minimum": 1,
                      "type": "integer"
                    },
                    "component": {
                      "description": "The component a free point is in; left out, \"\" or null: the root",
                      "type": [
                        "string",
                        "null"
                      ]
                    },
                    "constraint": {
                      "description": "A sketch's constraint (k<n>)",
                      "type": "string"
                    },
                    "curve": {
                      "description": "A sketch's curve (c<n>)",
                      "type": "string"
                    },
                    "design": {
                      "const": true,
                      "description": "The whole design, alone: no place, never orphaned",
                      "type": "boolean"
                    },
                    "dimension": {
                      "description": "A sketch's dimension (k<n>)",
                      "type": "string"
                    },
                    "edge": {
                      "description": "An edge of the body, by its name",
                      "type": "string"
                    },
                    "face": {
                      "description": "A face of the body, by its name",
                      "type": "string"
                    },
                    "feature": {
                      "description": "A feature (F3)",
                      "type": "string"
                    },
                    "occurrence": {
                      "description": "The occurrence that places the body or the point's component (O1/O4); \"\" the root's",
                      "type": "string"
                    },
                    "parameter": {
                      "description": "A parameter, by its name",
                      "type": "string"
                    },
                    "point": {
                      "description": "A sketch's point (p<n>)",
                      "type": "string"
                    },
                    "sketch": {
                      "description": "A sketch (its uid), with one of curve, point, constraint and dimension",
                      "type": "string"
                    },
                    "vertex": {
                      "description": "A vertex of the body, by its name",
                      "type": "string"
                    }
                  },
                  "type": "object"
                }
              },
              "required": [
                "item"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "component": {
                  "description": "A component (C2)",
                  "type": "string"
                }
              },
              "required": [
                "component"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "annotation": {
                  "description": "An annotation's number",
                  "minimum": 1,
                  "type": "integer"
                }
              },
              "required": [
                "annotation"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "place": {
                  "description": "A Named Place's number: 2 for P2",
                  "minimum": 1,
                  "type": "integer"
                }
              },
              "required": [
                "place"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "todo": {
                  "description": "A to-do's number: 3 for C3",
                  "minimum": 1,
                  "type": "integer"
                }
              },
              "required": [
                "todo"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "page": {
                  "description": "A page's number: 1 for N1",
                  "minimum": 1,
                  "type": "integer"
                }
              },
              "required": [
                "page"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "file": {
                  "description": "A file's number: 1 for F1",
                  "minimum": 1,
                  "type": "integer"
                }
              },
              "required": [
                "file"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "drawing": {
                  "description": "A drawing's id"
                }
              },
              "required": [
                "drawing"
              ],
              "type": "object"
            }
          ]
        },
        {
          "type": "null"
        }
      ],
      "description": "A component or an item of the model with a place; null: no pin"
    }
  },
  "required": [
    "cmd",
    "id",
    "target"
  ],
  "title": "pin_page",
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

Notebook

| Command | Fields | Result |
|---|---|---|
| `pin_page` | `id`, `target` (always given: an item or a component, or `null`, which takes the pin away), `shows` (`first_lines`, `title` or `pin`) | `changed` |
