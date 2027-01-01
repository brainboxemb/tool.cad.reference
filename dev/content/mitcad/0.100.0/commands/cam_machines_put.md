{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_machines_put",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_machines_put.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_machines_put.json)

CAM: posts, machines and tool libraries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_machines_put.json)

## Native command JSON Schema

Puts several machines with their tool libraries into the design as one undo step, each replacing the machine of its id, or none when one is refused; the operations on a machine that cut with a renumbered tool follow it to its new number. Result: machines (their ids). A renumber is refused when an operation that does not follow uses its new number, unless that number is in take\_waiting (model\_reference \{"section": "CAM: machine and tool libraries"\}) Its reference: model\_reference \{"command": "cam\_machines\_put"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_machines_put" ` | Yes |  |  |
| ` machines ` | ` array ` of (` object `) | Yes | The machines, each as cam\_machine\_put takes it: id, machine, tools | minItems: ` 1 ` |
| ` renumbered ` | ` array ` of (` object `) | No | Tools given another number: \{machine (its id), from, to\}; the operations that cut with the tool follow it |  |
| ` take_waiting ` | ` array ` of (` integer `) | No | Numbers whose operations wait for a tool (none has the number) and take the tool renumbered to it |  |


### Structure: ` machines `

- ` Array item ` — ` object `
    - ` id ` — ` string ` (required in this object): pattern: ` "^[A-Za-z0-9_-]{1,64}$" `
    - ` machine ` — ` object ` (required in this object)
    - ` origin ` — ` object `
    - ` tools ` — ` object `

### Structure: ` renumbered `

- ` Array item ` — ` object `
    - ` from ` — ` integer ` (required in this object): minimum: ` 0 `
    - ` machine ` — ` string ` (required in this object): minLength: ` 1 `
    - ` to ` — ` integer ` (required in this object): minimum: ` 1 `

### Structure: ` take_waiting `

- ` Array item ` — ` integer `: minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_machines_put",
    "machines": [
      {
        "id": "router",
        "machine": {
          "controller": "grbl",
          "max_feed": 5000,
          "name": "Router",
          "rapid_feed": 8000,
          "spindle": {
            "max_rpm": 24000,
            "min_rpm": 8000,
            "nose_diameter": 52,
            "nose_length": 60
          },
          "travel": {
            "max": [
              800,
              600,
              0
            ],
            "min": [
              0,
              0,
              -80
            ]
          }
        },
        "tools": {
          "tools": [
            {
              "diameter": 6,
              "flute_length": 18,
              "length": 25,
              "name": "6 mm flat",
              "number": 5,
              "shape": {
                "kind": "flat"
              }
            }
          ]
        }
      }
    ],
    "renumbered": [
      {
        "from": 1,
        "machine": "router",
        "to": 5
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
  "description": "Puts several machines with their tool libraries into the design as one undo step, each replacing the machine of its id, or none when one is refused; the operations on a machine that cut with a renumbered tool follow it to its new number. Result: machines (their ids). A renumber is refused when an operation that does not follow uses its new number, unless that number is in take_waiting (model_reference {\"section\": \"CAM: machine and tool libraries\"}) Its reference: model_reference {\"command\": \"cam_machines_put\"}.",
  "examples": [
    {
      "cmd": "cam_machines_put",
      "machines": [
        {
          "id": "router",
          "machine": {
            "controller": "grbl",
            "max_feed": 5000,
            "name": "Router",
            "rapid_feed": 8000,
            "spindle": {
              "max_rpm": 24000,
              "min_rpm": 8000,
              "nose_diameter": 52,
              "nose_length": 60
            },
            "travel": {
              "max": [
                800,
                600,
                0
              ],
              "min": [
                0,
                0,
                -80
              ]
            }
          },
          "tools": {
            "tools": [
              {
                "diameter": 6,
                "flute_length": 18,
                "length": 25,
                "name": "6 mm flat",
                "number": 5,
                "shape": {
                  "kind": "flat"
                }
              }
            ]
          }
        }
      ],
      "renumbered": [
        {
          "from": 1,
          "machine": "router",
          "to": 5
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_machines_put"
    },
    "machines": {
      "description": "The machines, each as cam_machine_put takes it: id, machine, tools",
      "items": {
        "properties": {
          "id": {
            "pattern": "^[A-Za-z0-9_-]{1,64}$",
            "type": "string"
          },
          "machine": {
            "type": "object"
          },
          "origin": {
            "type": "object"
          },
          "tools": {
            "type": "object"
          }
        },
        "required": [
          "id",
          "machine"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "renumbered": {
      "description": "Tools given another number: {machine (its id), from, to}; the operations that cut with the tool follow it",
      "items": {
        "additionalProperties": false,
        "properties": {
          "from": {
            "minimum": 0,
            "type": "integer"
          },
          "machine": {
            "minLength": 1,
            "type": "string"
          },
          "to": {
            "minimum": 1,
            "type": "integer"
          }
        },
        "required": [
          "machine",
          "from",
          "to"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "take_waiting": {
      "description": "Numbers whose operations wait for a tool (none has the number) and take the tool renumbered to it",
      "items": {
        "minimum": 1,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "machines"
  ],
  "title": "cam_machines_put",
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

CAM: posts, machines and tool libraries

| Command | Fields | Result |
|---|---|---|
| `cam_machines_put` | `machines` (at least one, each as `cam_machine_put` takes it: `{id, machine, tools, origin}`), `renumbered` (`[{machine, from, to}]`: tools given another number), `take_waiting` (numbers whose operations wait for a tool, none having the number, and take the tool renumbered to it) | `{machines: [ids]}`: every machine put, each replacing the one of its id, as one undo step `Set CAM Machines`, or none when one is refused. The operations of the setups on a machine that cut with a renumbered tool (`tool`, a rest machining's `from_tool`) follow it to its new number. Refused: a renumber whose new number an operation uses that does not follow ("An operation uses a number a renumbered tool would take: it would then cut with that tool. Choose other numbers."), unless that number is in `take_waiting` (the user was asked); a `to` the machine has no tool of; one tool renumbered twice; the same machine twice |

### CAM: posts, machines and tool libraries > CAM: machine and tool libraries

The CNC Libraries window edits the user's machine library and the project's in
place (`cam_library_put`, `cam_library_delete`, `cam_library_tool_put`,
`cam_library_tool_delete`), and its tool table copies, moves, renumbers and
edits several tools at once, between machines of a design and of the
libraries (`cam_machines_put`, `cam_tools_place`, `cam_tool_uses`), and to
and from files (`cam_tools_read`, `cam_tools_export`). The standard tool
libraries (`cam_tool_libraries`, `cam_tool_library_put` and the rest) hold
tools by id; a machine's crib holds numbered entries, each naming its
library tool as its `source` and keeping some fields as its own
(`cam_crib_add`, `cam_crib_changes`, `cam_crib_update`,
`cam_crib_back_to_library`, `cam_default_tools`, `cam_crib_groups`,
`cam_tool_library_from_cribs`); a design's machine follows the crib it came
from (`cam_design_tool_changes`, `cam_design_tool_update`). The other
files of the user's CAM library: posts of your own (`cam/posts/<id>.json`),
holders (`cam/holders/<id>.json`), fixtures (`cam/fixtures/<name>.mitcad`)
and the shop's cutting data (`cam/cutting-data.json`, `cam_cutting_data`,
`cam_cutting_data_put`, read by `cam_cutting_calculate`). The project's
library has them too: [CNC library items](#cnc-library-items-and-their-places).
