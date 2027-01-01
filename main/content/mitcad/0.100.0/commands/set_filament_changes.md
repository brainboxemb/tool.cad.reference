{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_filament_changes",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_filament_changes.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_filament_changes.json)

Filament changes at print heights

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_filament_changes.json)

## Native command JSON Schema

Sets the whole schedule of filament changes and pauses of the design or of a print plate. Result: changes (the schedule as kept, sorted upwards). Its reference: model\_reference \{"command": "set\_filament\_changes"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changes ` | ` array ` of (` object `) | Yes | The whole schedule; \[\] takes it away |  |
| ` cmd ` | ` "set_filament_changes" ` | Yes |  |  |
| ` plate ` | ` string ` | No | A print plate by id or name; the design's own schedule when left out |  |


### Structure: ` changes `

- ` Array item ` — ` object `
    - ` appearance ` — ` string `: change: its appearance (else the material's default)
    - ` at ` — ` string \| object `: Instead of height: a plane, a construction plane ("F5"), an origin plane (xy, xz, yz) or a planar face \{"body", "face"\} (model\_reference \{"section": "Filament changes at planes and faces"\})
    - ` body ` — ` string `: With at a plane: the body (F2.b0) the height is measured from
    - ` height ` — ` number `: Where: mm above the print bed
    - ` kind ` — ` string `: A change to another filament (the default) or a pause; enum: ` ["change", "pause"] `
    - ` material ` — ` string `: change: the material printed from there
    - ` message ` — ` string `: pause: the message shown

### Upstream examples (not replay-verified)

```json
[
  {
    "changes": [
      {
        "height": 4,
        "kind": "pause",
        "message": "Insert the magnets"
      }
    ],
    "cmd": "set_filament_changes"
  },
  {
    "changes": [],
    "cmd": "set_filament_changes",
    "plate": "Vase"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the whole schedule of filament changes and pauses of the design or of a print plate. Result: changes (the schedule as kept, sorted upwards). Its reference: model_reference {\"command\": \"set_filament_changes\"}.",
  "examples": [
    {
      "changes": [
        {
          "height": 4,
          "kind": "pause",
          "message": "Insert the magnets"
        }
      ],
      "cmd": "set_filament_changes"
    },
    {
      "changes": [],
      "cmd": "set_filament_changes",
      "plate": "Vase"
    }
  ],
  "properties": {
    "changes": {
      "description": "The whole schedule; [] takes it away",
      "items": {
        "additionalProperties": false,
        "properties": {
          "appearance": {
            "description": "change: its appearance (else the material's default)",
            "type": "string"
          },
          "at": {
            "description": "Instead of height: a plane, a construction plane (\"F5\"), an origin plane (xy, xz, yz) or a planar face {\"body\", \"face\"} (model_reference {\"section\": \"Filament changes at planes and faces\"})",
            "type": [
              "string",
              "object"
            ]
          },
          "body": {
            "description": "With at a plane: the body (F2.b0) the height is measured from",
            "type": "string"
          },
          "height": {
            "description": "Where: mm above the print bed",
            "type": "number"
          },
          "kind": {
            "description": "A change to another filament (the default) or a pause",
            "enum": [
              "change",
              "pause"
            ],
            "type": "string"
          },
          "material": {
            "description": "change: the material printed from there",
            "type": "string"
          },
          "message": {
            "description": "pause: the message shown",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "cmd": {
      "const": "set_filament_changes"
    },
    "plate": {
      "description": "A print plate by id or name; the design's own schedule when left out",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "changes"
  ],
  "title": "set_filament_changes",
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

Filament changes at print heights

| Command | Fields | Result |
|---|---|---|
| `set_filament_changes` | `plate` (a print plate's id or name; the design's own schedule when left out); `changes`: the whole schedule, `[{height, kind, material, appearance, message}]` (or `at`, a plane or planar face, and `body` in place of `height`: [at planes and faces](#filament-changes-at-planes-and-faces)) (`kind` `change`, the default, or `pause`); `[]` takes it away (a plate then prints with the design's) | `{"changes"}`, the schedule as kept (events at heights first, upwards, then those at planes and faces in their order); undo step `Set Filament Changes`, `Set Filament Changes of Short`, or `Clear Filament Changes…`, which recomputes nothing; none when nothing changes. Refused: an unknown plate, material or appearance, a height out of range, two events at one height, a change without a material, a pause with one, a message on a change, and the refusals of events at planes and faces (below) |

## Filament changes at print heights

| Query | Fields | Result |
|---|---|---|
| `filament_changes` | `plate` (id or name; the design's own schedule when left out), `trial` (one event as `set_filament_changes` takes it, not in the schedule: below) | `plate` (`{id, name}` or null), `inherited` (the plate takes the design's), `layer_height`, `first_layer_height` (the plate's process), `start` (the filament the plate starts with: its first body's `{material, appearance, name}`), `choices` (what a change can change to: each of the design's own materials in each appearance it offers, `{material, appearance, name, color}`; Send to Slicer's rows), `changes`: `[{height, kind, material, appearance, message, material_name, color, boundary, print_z, layer, source, place, at, body, places, left_out, warning, found_as, event}]` (`height` the height used: given, or worked out, null when left out; `boundary` the layer boundary it happens at, `print_z` what the slicer gets, `layer` that layer's number from 1; `source` `height`, `plane` or `face`; `place` where it is, in words: `10 mm`, `Plane3`, `a face of Body1`; `at`, `body` and a face's `places` for an event at a plane or face; `left_out` and its `warning` in words, `left_out` also for the earlier of two on one boundary; `found_as` a face an edit renamed, by the name it is found as; `event` the event as the schedule keeps it, to edit and set again; `error` for an unknown material), `notes`, `schedules`: `[{plate, name, events}]` of the whole design; with `trial` also `trial`: `{height, place, body, warning}` |
| `filament_change_preview` | `bodies` (uids; when left out every shown printed body, a [reference wing](solid-features.md#wing-structure-ribs-and-spars) only when a plate has it) | What Send to Slicer draws over the view while its Filament changes section is open: `bands` (`[{color: "#RRGGBB", triangles: [x, y, z, …]}]`, nine numbers per triangle, design mm: each shown placement cut at its plate's layer boundaries in the colours it prints with, as `print_colors`), `rings` (six numbers per segment: where each change's boundary crosses the placement), `notes` (events left out) |

```json
{"cmd": "set_filament_changes", "changes": [
  {"height": 10, "material": "pla_two", "appearance": "blue_pla"},
  {"height": 4, "kind": "pause", "message": "Insert the magnets"}]}
{"query": "filament_changes"}
→ {"plate": null, "inherited": false, "layer_height": 0.2, "first_layer_height": 0.2,
   "changes": [{"height": 4.0, "kind": "pause", "message": "Insert the magnets",
                "boundary": 4.0, "print_z": 4.2, "layer": 21, ...},
               {"height": 10.0, "kind": "change", "material": "pla_two",
                "appearance": "blue_pla", "material_name": "PLA Two", "color": "#0000FF",
                "boundary": 10.0, "print_z": 10.2, "layer": 51, ...}], ...}
```

Tests: `print_changes` (validation, layer rounding, the events placed,
the triangles cut into bands), `core/model-tests/print/src/filament_change_tests.rs`
(mock kernel: the two-colour box edited, undone, redone, saved and
reopened; each slicer's file read back; a rotated print bed; two bodies
sharing a plate and a conflict; a plate's own schedule; `model_render`'s
and USDZ's print colours).

### Filament changes at print heights > Filament changes at planes and faces

```json
{"cmd": "set_filament_changes", "changes": [
  {"at": "F5", "material": "pla_two", "appearance": "blue_pla"},
  {"at": {"body": "F2.b0", "face": "F2:end(r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]})"},
   "kind": "pause", "message": "Insert the nuts"}]}
{"query": "filament_changes"}
→ {"changes": [{"height": 12.0, "source": "plane", "at": "F5", "body": "F2.b0",
                "place": "Plane1", "boundary": 12.0, "print_z": 12.2, "layer": 61, ...},
               {"height": 40.0, "source": "face", "place": "a face of Body1",
                "places": [{"kind": "face", "body": "F2.b0", "name": "F2:end(…)"}],
                "left_out": true, ...}], ...}
```

Tests: `core/model-tests/print/src/filament_change_tests.rs` (mock kernel:
a change at a construction plane follows its offset, one at a face follows
the body's growth, a plane not level in the print orientation is left out
with its warning, two bodies at different levels warn once, save and
reopen keep the references; the Bambu-family and PrusaSlicer events carry
the plane's height and move with it); `print_changes` (the references'
validation, the ring's segments).
