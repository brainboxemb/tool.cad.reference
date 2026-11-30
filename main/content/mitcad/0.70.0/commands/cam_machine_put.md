{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "cam_machine_put",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/cam_machine_put.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/cam_machine_put.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/cam_machine_put.json)

## Native command JSON Schema

Puts a machine with its tool library into the design, replacing the machine of its id. Result: machine (its id). Its reference: model\_reference \{"command": "cam\_machine\_put"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_machine_put" ` | Yes |  |  |
| ` machine ` | ` object ` | Yes | The machine: id (letters, digits, \_ and -), machine \{name, controller (grbl, grblhal, reprapfirmware, millenniumos, mach3, mach4, linuxcnc), travel \{min, max\} (mm, machine coordinates), spindle \{min\_rpm, max\_rpm, spin\_up\_seconds, nose\_diameter, nose\_length\}, max\_feed, rapid\_feed (mm/min), zones, tool\_changer, park\}, tools \{tools\} (model\_reference \{"section": "CAM: setups, operations and machines"\}) |  |


### Structure: ` machine `

- ` id ` — ` string ` (required in this object): pattern: ` "^[A-Za-z0-9_-]{1,64}$" `
- ` machine ` — ` object ` (required in this object)
- ` origin ` — ` object `
- ` tools ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_machine_put",
    "machine": {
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
      }
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts a machine with its tool library into the design, replacing the machine of its id. Result: machine (its id). Its reference: model_reference {\"command\": \"cam_machine_put\"}.",
  "examples": [
    {
      "cmd": "cam_machine_put",
      "machine": {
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
        }
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_machine_put"
    },
    "machine": {
      "description": "The machine: id (letters, digits, _ and -), machine {name, controller (grbl, grblhal, reprapfirmware, millenniumos, mach3, mach4, linuxcnc), travel {min, max} (mm, machine coordinates), spindle {min_rpm, max_rpm, spin_up_seconds, nose_diameter, nose_length}, max_feed, rapid_feed (mm/min), zones, tool_changer, park}, tools {tools} (model_reference {\"section\": \"CAM: setups, operations and machines\"})",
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
    }
  },
  "required": [
    "cmd",
    "machine"
  ],
  "title": "cam_machine_put",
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

CAM: setups, operations and machines

| Command | Fields | Result |
|---|---|---|
| `cam_machine_put` | `machine`: `{id, machine: {name, controller, travel, spindle, max_feed, rapid_feed, zones, tool_changer, park}, tools: {tools}}` | `{"machine": id}`; replaces the machine of its id; undo `Set CAM Machine`. Refused: a controller MitCad does not write for ("The machine Router has a controller MitCad does not write for."), a dialect of the other kind of machine ("The machine Router is a milling machine; Fanuc (turning) writes for lathes.", "The lathe Lathe needs a lathe controller; grbl writes for milling machines.", mitcad#2119), two tools of one number |

## CAM: turning on a lathe

- **A lathe** (`cam_machine_put`): a machine with `"lathe":
  {"turret_stations", "chuck_diameter", "chuck_length", "axes"}` and a
  turning dialect as its `controller` (`fanuc_turning`; a milling
  dialect is refused, as a turning dialect on a mill is, in words that
  name the kind the dialect writes for). Its `travel`
  and `zones` are in the lathe's axes: X the controlled point's distance
  from the spindle axis (a radius; Y unused), Z along the spindle. `axes`
  (`c`, `live_tools`, `y`, `b`) are kept for later work and unused.
  `cam_dialects` lists the turning dialects with `"lathe": true`.
