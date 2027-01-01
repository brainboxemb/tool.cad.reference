{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "play_study",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/play_study.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/play_study.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/play_study.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Motion studies and contact sets > Motion study and contact set commands and queries

| Command | Fields | Result |
|---|---|---|
| `play_study` | `study`, `step` (both required) | `values` (per joint uid, per motion), `flexible` (when keys for flexible occurrences are played: per occurrence uid, joint uid and motion), `fraction`, `contact` (when a contact stopped it), `study`, `step`; the keyed joints driven from where they are straight to their values at the step, stopping at the first contact, and kept: one undo step `Play Study1` |

### Motion studies and contact sets > Motion studies, contact sets and contact

- **Motions that stop at contact:** `drive_joint`, `drag_occurrence` and
  the `joint_drag` query, `play_study`, and the
  [previews](#motion-previews). A motion is sampled from where it starts
  (Drive Joint and a study's straight path: every 5° of a turn and 1 mm
  of a slide, at most 64 samples; a drag: every 2 mm of the grabbed
  point, at most 16; a study's playback: every step), each sample the
  document's state with the joints driven there and recomputed (the
  joints solved as Drive Joint solves them, so constraints and other
  joints follow), and at the first sample with a contact the step before
  it is bisected 14 times: the motion stops at the last state without
  one. Values are held within the joints' limits. Without contact sets
  nothing is sampled.

## Joints and motion collision checks

Whether bodies run into each other, or come closer than wanted, while a
joint goes over its range or a motion study over its steps is asked with the
`interference` query's `motion`
([Interference over a
motion](construction-measure.md#interference-over-a-motion)), which also tells a clear motion's least clearance.
`motion_pose` gives where one position of the motion puts the occurrences;
`play_study` and `drive_joint` keep it. The motion is the playback's (motion
links, constraints and flexible occurrences follow), but it goes on through
the contacts of contact sets. `assembly_path` ([Assembly
paths](#assembly-paths)) stays for a body on its way into place.

## Motion study keys for a flexible occurrence

- The key moves the joint for that occurrence alone: playing the study
  (`play_study` and its preview) drives the occurrence's own position of
  the motion, held within the joint's limits (the options' limit of a
  linked design), as Drive Joint in the occurrence does, and stops at the
  first contact of a contact set. The `study_placements` of an animated
  export are worked out with those values too, but the export moves only
  the occurrences the root places, not the parts inside a flexible
  occurrence.

- The design file keeps it as the key's `occurrence` (left out without
  one). `add_motion_study`, `edit_motion_study`, `set_study_key` and
  `remove_study_key` take it (`set_study_key` without a `value` keys
  where the joint is for the occurrence); `motion_studies` gives it with
  `occurrence_name`, `study_values` and `play_study` give the values of
  such keys under `flexible` (per occurrence uid, joint uid and motion).

### Import and export > Animated USDZ

- **From a motion study** (`study`, [Motion studies and contact sets](assemblies.md#motion-studies-and-contact-sets)):
  frames from step `from` (default 0) to `to` (default the study's
  `steps`), `frames` of them evenly apart (default one per step, both ends
  included). At each frame the study's keyed joints are driven to their
  values there and solved as `play_study` solves them; contact sets do not
  stop it. The occurrences written whose placement differs from the
  design's at some frame are sampled; a study that moves none of them, or
  whose keyed joint fails at a step, is refused.

### Import and export > Saving an assembly as a single body

- **What goes in.** Every visible solid body of the occurrence and of the
  components inside it (`Document::instances`: its light bulb, its
  occurrences' and its component's Bodies folder shown), but a
  [reference wing](solid-features.md#wing-structure-ribs-and-spars)
  where anything else is shown, placed as it is shown: the evaluated placements at the timeline marker, which hold the
  joints' pose (a step of a motion study kept by `play_study`, a
  `drive_joint`) and flexible occurrences as they flex. A component
  placed more than once gives one solid for each placement. `solids`
  counts the bodies taken, a body placed twice twice.
