{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "cam_machines_put",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/cam_machines_put.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/cam_machines_put.json)

CAM: machine libraries edited in place and tool tables

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/cam_machines_put.json)

## Native command JSON Schema

Puts several machines with their tool libraries into the design as one undo step, each replacing the machine of its id, or none when one is refused; the operations on a machine that cut with a renumbered tool follow it to its new number. Result: machines (their ids). A renumber is refused when an operation that does not follow uses its new number, unless that number is in take\_waiting (model\_reference \{"section": "CAM: machine libraries edited in place and tool tables (mitcad#2839)"\}) Its reference: model\_reference \{"command": "cam\_machines\_put"\}.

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
  "description": "Puts several machines with their tool libraries into the design as one undo step, each replacing the machine of its id, or none when one is refused; the operations on a machine that cut with a renumbered tool follow it to its new number. Result: machines (their ids). A renumber is refused when an operation that does not follow uses its new number, unless that number is in take_waiting (model_reference {\"section\": \"CAM: machine libraries edited in place and tool tables (mitcad#2839)\"}) Its reference: model_reference {\"command\": \"cam_machines_put\"}.",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

CAM: machine libraries edited in place and tool tables

| Command | Fields | Result |
|---|---|---|
| `cam_machines_put` | `machines` (each as `cam_machine_put` takes it), `renumbered` (`[{machine, from, to}]`: tools given another number), `take_waiting` (numbers) | `{machines: [ids]}`: every machine put, replacing the one of its id, as one undo step `Set CAM Machines`, or none when one is refused. The operations of the setups on a machine that cut with a renumbered tool (`tool`, a rest machining's `from_tool`) follow it to its new number. Refused: a renumber whose new number an operation uses that does not follow ("An operation uses a number a renumbered tool would take: it would then cut with that tool. Choose other numbers."), unless that number is in `take_waiting` (the user was asked); a `to` the machine has no tool of; one tool renumbered twice; the same machine twice |
