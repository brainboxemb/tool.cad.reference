{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "play_study",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/play_study.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/play_study.json)

Motion studies and contact sets

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/play_study.json)

## Native command JSON Schema

Moves the joints to a study's values at a step. Result: the joints' values, study, step; contact when a contact set stopped it. Its reference: model\_reference \{"command": "play\_study"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "play_study" ` | Yes |  |  |
| ` step ` | ` number ` | Yes | The step |  |
| ` study ` | ` string ` | Yes | The motion study by its name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "play_study",
    "step": 25,
    "study": "Swing"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves the joints to a study's values at a step. Result: the joints' values, study, step; contact when a contact set stopped it. Its reference: model_reference {\"command\": \"play_study\"}.",
  "examples": [
    {
      "cmd": "play_study",
      "step": 25,
      "study": "Swing"
    }
  ],
  "properties": {
    "cmd": {
      "const": "play_study"
    },
    "step": {
      "description": "The step",
      "type": "number"
    },
    "study": {
      "description": "The motion study by its name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "study",
    "step"
  ],
  "title": "play_study",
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

Motion studies and contact sets

| Command | Fields | Result |
|---|---|---|
| `play_study` | `study`, `step` | `values` (per joint uid, per motion), `fraction`, `contact`; the keyed joints driven from where they are straight to their values at the step, stopping at the first contact, and kept: one undo step `Play Study1` |

### Import and export > Animated USDZ

- **From a motion study** (`study`, [Motion studies and contact sets](commands-2.md#motion-studies-and-contact-sets)):
  frames from step `from` (default 0) to `to` (default the study's
  `steps`), `frames` of them evenly apart (default one per step, both ends
  included). At each frame the study's keyed joints are driven to their
  values there and solved as `play_study` solves them; contact sets do not
  stop it. The occurrences written whose placement differs from the
  design's at some frame are sampled; a study that moves none of them, or
  whose keyed joint fails at a step, is refused.

## Saving an assembly as a single body

- **What goes in.** Every visible solid body of the occurrence and of the
  components inside it (`Document::instances`: its light bulb, its
  occurrences' and its component's Bodies folder shown), placed as it is
  now: the evaluated placements at the timeline marker, which hold the
  joints' pose (a step of a motion study kept by `play_study`, a
  `drive_joint`) and flexible occurrences as they flex. A component placed
  more than once gives one solid for each placement. `solids` counts the
  bodies taken, a body placed twice twice.

## Motion studies and contact sets

- **Motions that stop at contact:** `drive_joint`, `drag_occurrence` and
  the `joint_drag` query, `play_study`, and the previews below. A motion
  is sampled from where it starts (Drive Joint and a study's straight
  path: every 5° of a turn and 1 mm of a slide, at most 64 samples; a
  drag: every 2 mm of the grabbed point, at most 16; a study's playback:
  every step), each sample the document's state with the joints driven
  there and recomputed (the joints solved as Drive Joint solves them, so
  constraints and other joints follow), and at the first sample with a
  contact the step before it is bisected 14 times: the motion stops at the
  last state without one. Values are held within the joints' limits.
  Without contact sets nothing is sampled.
