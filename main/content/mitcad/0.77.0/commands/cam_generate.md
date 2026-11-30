{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "cam_generate",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/cam_generate.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/cam_generate.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/cam_generate.json)

## Native command JSON Schema

Computes the toolpaths of a setup (every setup when left out) and records each operation's fingerprint. Result: setups (each with its operations' state, cut\_length, duration, moves and error, and the machine check's findings). Its reference: model\_reference \{"command": "cam\_generate"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_generate" ` | Yes |  |  |
| ` setup ` | ` integer \| string ` | No | The setup; every setup when left out: its id (a number) or its name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_generate"
  },
  {
    "cmd": "cam_generate",
    "setup": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Computes the toolpaths of a setup (every setup when left out) and records each operation's fingerprint. Result: setups (each with its operations' state, cut_length, duration, moves and error, and the machine check's findings). Its reference: model_reference {\"command\": \"cam_generate\"}.",
  "examples": [
    {
      "cmd": "cam_generate"
    },
    {
      "cmd": "cam_generate",
      "setup": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_generate"
    },
    "setup": {
      "description": "The setup; every setup when left out: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "cam_generate",
  "type": "object",
  "x-mitcad-restrictions": [
    "Toolpaths are not saved; the cam_toolpaths and cam_post queries compute them again.",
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
| `cam_generate` | `setup` (every setup when left out) | `{"setups": [{id, name, operations: [{id, name, state (up_to_date, failed, suppressed), cut_length (mm), duration (minutes), moves, error}], findings, error}]}`; undo `Generate Toolpaths` when a fingerprint changed |

## CAM: setups, operations and machines

- **Out of date:** `cam_generate` records in each operation that computes
  the fingerprint of its inputs (`generated`: its definition and its
  setup's but the setup's eye and the values as typed, its tool, the
  work frame and stock, its values as evaluated now, the versions of the bodies and sketches it
  reads and where their occurrences place them). The queries
  give each operation's `state`: `up_to_date`, `out_of_date` (the
  fingerprint differs: the model or the operation changed),
  `not_generated` or `suppressed`. Toolpaths are not saved.

## CAM: turning on a lathe

- **`cam_generate`, `cam_toolpaths`:** as for milling, `"turning": true`;
  a toolpath's `toolpath.moves` lie in the section's plane in work
  coordinates (`[x, 0, z]`, x a radius, arcs as short lines, feeds per
  revolution) for the view, `turn_path` the moves as computed (`[x, z]`,
  arcs about `center` with `cw`, threading moves with their `lead`, and
  the `cycle` a post may write). The lathe check (`findings`, when the
  setup has its `placement`: its Z is the work zero's machine Z) finds
  the station not on the turret, a spindle speed or limit beyond the
  spindle, a feed (per revolution times the speed) beyond `max_feed`, the
  travel, the zones and the chuck.

## CAM: live tools on a lathe's C axis

- **`cam_generate`, `cam_toolpaths`:** a live operation's `toolpath`
  is in the setup's work coordinates (the diameter's moves wrapped round
  the axis, as short lines), `live` `{side, path}` the path as computed:
  `side` `{"kind": "face"}` or `{"kind": "diameter", "radius"}` (the
  cylinder it is unrolled on), `path` a milling toolpath (feeds per
  minute) in its frame: on the face the work coordinates, on the
  diameter `[length round the cylinder, work Z, distance from the axis]`.
  The lathe check (`findings`) also finds a lathe without the C axis and
  live tools, a live speed beyond the live spindle's and a feed beyond
  `max_feed`, with the travel, the zones and the chuck at each point's
  distance from the axis.

## CAM: live tools on the sub-spindle

- **The lathe check** (`cam_generate`'s and `cam_toolpaths`' `findings`
  with the setup's `placement`): the hand-over's jaws' face where it
  grips and where it pulls the part back to within the sub-spindle's
  `travel` ("The hand-over before Parting Off 1: the sub-spindle goes
  beyond its travel.") and the synchronized speed within both spindles'
  ("… the synchronized speed is outside what the spindles can do."); the
  sub-spindle's turning at its speeds ("Turn Facing 2: the spindle limit
  is above what the sub-spindle can do."), and the main spindle's
  part-off the hand-over grips before at both spindles' speeds
  (mitcad#2527); its operations' tools, turning
  and live, at their machine places where the sub-spindle holds the part
  (pulled back by the hand-over's `withdraw`) within the turret's travel,
  clear of the zones, of the main chuck and of the sub-spindle's
  ("Drill 1: the tool runs into the sub-spindle's chuck.": behind its
  jaws' face within its diameter); their places in `at` where the view
  draws them. A lathe without a sub-spindle: "Drill 1: the lathe has no
  sub-spindle to hold the part's back."

## CAM: the sub-spindle's body, its moving zones and a Z-only control

- **The lathe check** (`cam_generate`'s and `cam_toolpaths`' `findings`
  with the setup's `placement`): every operation's tool clear of the
  sub-spindle's chuck and housing and of its zones where the sub-spindle
  is as it cuts: where the hand-over left it for its own operations,
  gripping for the parting off it holds the part through, waiting for
  the main spindle's. "Drill 1: the tool runs into the sub-spindle's
  chuck.", "Drill 1: the tool runs into the sub-spindle's housing.",
  "Turn Facing 2: the tool runs into Sub guard, which moves with the
  sub-spindle."; their places in `at` where the view draws the moves.
  The findings come by operation, the hand-over's before its
  operation's own.

- **An operation on the main spindle after the sub-spindle's** (its
  first not suppressed one): `cam_generate` refuses it (`state`
  `failed`, `error` "It is on the main spindle after the sub-spindle's
  operations: move it before them.") and computes the others;
  `cam_setups` and `cam_operations` give it a `problem` with the same
  words; `cam_post` and `cam_simulate` refuse the setup with it
  ("Turn Facing 3: It is on the main spindle after …").
