{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "find_simulation_bolts",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/find_simulation_bolts.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/find_simulation_bolts.json)

Simulation: bolts found on the design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/find_simulation_bolts.json)

## Native command JSON Schema

Finds a simulation study's bolts (mitcad#3355): each study body that is an inserted library fastener with a nominal diameter and length (M5x20) or has a modeled external thread, and whose shank passes through holes of at least two other study bodies, becomes a bolt body with its pretension section in the middle of the clamped body under the head and a proposed force preload (70 % of a property class 8.8 bolt's yield strength over its stress area); bolts added by hand stay, a found bolt keeps its name, preload and suppression. One undo step (none when nothing changes). Result: bolts. Its reference: model\_reference \{"command": "find\_simulation\_bolts"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "find_simulation_bolts" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "find_simulation_bolts",
    "name": "Bracket"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Finds a simulation study's bolts (mitcad#3355): each study body that is an inserted library fastener with a nominal diameter and length (M5x20) or has a modeled external thread, and whose shank passes through holes of at least two other study bodies, becomes a bolt body with its pretension section in the middle of the clamped body under the head and a proposed force preload (70 % of a property class 8.8 bolt's yield strength over its stress area); bolts added by hand stay, a found bolt keeps its name, preload and suppression. One undo step (none when nothing changes). Result: bolts. Its reference: model_reference {\"command\": \"find_simulation_bolts\"}.",
  "examples": [
    {
      "cmd": "find_simulation_bolts",
      "name": "Bracket"
    }
  ],
  "properties": {
    "cmd": {
      "const": "find_simulation_bolts"
    },
    "name": {
      "description": "The study",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "find_simulation_bolts",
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

Simulation: bolts found on the design

| Command | Fields | Result |
|---|---|---|
| `find_simulation_bolts` | `name` (the study) | `bolts`: the study's bolts after the finding; undo step `Edit Joint` (none when nothing changes) |

## Simulation: bolts found on the design

Bolts found on the design (the finding in
`core/model/src/document/simulation_bolt_finder.rs`, the sizes, the
proposed preload, the section's place and the merging in
`core/model/src/simulation/bolt_finder.rs`). `find_simulation_bolts`
proposes a bolt body for each study body that is a bolt and passes through
two of the study's other bodies; the user keeps, edits or suppresses each
as a contact found by `find_simulation_contacts`.

```json
{"cmd": "find_simulation_bolts", "name": "Joint"}
→ {"bolts": [{"name": "Bolt1", "bolt": "body", "body": "F4.b0",
              "section": {"origin": [0, 0, -4], "direction": [0, 0, 1]},
              "preload": "force", "force": 6354, "automatic": true,
              "nominal": {"source": "library", "designation": "M5x20",
                          "diameter": 5, "length": 20, "pitch": 0.8}}]}
```

## Simulation: bodies in their occurrences

A study takes each body
where the design places it, not in its component's own coordinates: the
body's shape is moved by its occurrence's placement (nested placements and
a flexible occurrence's joints included, `Document::path_transform`)
before it is meshed, searched for contacts (`find_simulation_contacts`,
automatic contacts) and for bolts (`find_simulation_bolts`, a body bolt's
section found on its shank), so every study input and result is in the
design's coordinates: loads' and supports' axes, remote load points,
bolt sections, probes (`simulation_results` `at`, `simulation_report`
`probes`) and the results views (`simulation_field`, `simulation_mesh`).

- **Refusal.** A body the kernel cannot move is refused in words (`body
  Bolt cannot be meshed: it cannot be placed where its component is: …`;
  `find_simulation_contacts` and `find_simulation_bolts`: `… body Bolt
  cannot be placed where its component is: …`).

## Simulation: a component placed repeatedly

- **Names.** A body the study has in more than one placement is named
  with its placement wherever the study names it in words: the
  `simulation_studies` query's `body_names` (`Body1 in Screw:2`), the
  check's problems, the results' bodies (the probe's `body`, the mesh's
  bodies), the report, and the refusals of a solve, `find_simulation_contacts`
  and `find_simulation_bolts`.

- **Bolts.** A bolt body's file form takes `occurrence` (uids, left out
  when empty) beside `body`: the study body it is on is the one with the
  same body and path; when either path is left out, the body's only
  placement in the study (`SimulationStudy::body_index`). A bolt that
  names no placement of a body the study has in several is refused
  (`<study>: bolt …: its body is in the study in more than one placement;
  pick it in the placement meant`), as is one on a placement the study
  does not have (`… its body is not in the study in that placement`).
  `find_simulation_bolts` finds one bolt per study body: a screw placed
  twice through two plates is two bolts, each with the study body's
  `occurrence` and the section on its own shank. A fresh finding keeps
  each automatic bolt on its own placement (its name, preload and
  suppression), and a bolt added by hand on one placement keeps only that
  placement from being proposed again. A bolt body's section left out is
  found on its own placement's shank.
