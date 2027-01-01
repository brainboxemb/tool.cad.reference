{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_print_orientation",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_print_orientation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_print_orientation.json)

A body's print orientation

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_print_orientation.json)

## Native command JSON Schema

Sets how a body lies on the print bed: a planar face of it that goes down, or a direction in the body's own coordinates that points down onto the bed (it needs no face, so it stays where an option of the design changes the body's faces; a move or an align that turns the body turns it too). It replaces the body's print bed face or direction; neither takes it away. The 3MF, STL and OBJ exports on the bed, the print plates and Print Analysis lay the body so. Result: print\_orientation (face and faces, or down; error when it cannot be used), null when taken away. Its reference: model\_reference \{"command": "set\_print\_orientation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_print_orientation" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body (a solid or mesh body) (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` down ` | ` array ` of (` number `) | No | A direction (any length) in the body's own coordinates pointing down onto the bed, e.g. \[0, 0, 1\] to print the body upside down | minItems: ` 3 `; maxItems: ` 3 ` |
| ` face ` | ` string ` | No | A planar face of the body at the marker by its topological name |  |


### Structure: ` down `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_print_orientation",
    "down": [
      0,
      0,
      1
    ],
    "uid": "F2.b0"
  },
  {
    "cmd": "set_print_orientation",
    "face": "F2:end(r{c1})",
    "uid": "F2.b0"
  },
  {
    "cmd": "set_print_orientation",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets how a body lies on the print bed: a planar face of it that goes down, or a direction in the body's own coordinates that points down onto the bed (it needs no face, so it stays where an option of the design changes the body's faces; a move or an align that turns the body turns it too). It replaces the body's print bed face or direction; neither takes it away. The 3MF, STL and OBJ exports on the bed, the print plates and Print Analysis lay the body so. Result: print_orientation (face and faces, or down; error when it cannot be used), null when taken away. Its reference: model_reference {\"command\": \"set_print_orientation\"}.",
  "examples": [
    {
      "cmd": "set_print_orientation",
      "down": [
        0,
        0,
        1
      ],
      "uid": "F2.b0"
    },
    {
      "cmd": "set_print_orientation",
      "face": "F2:end(r{c1})",
      "uid": "F2.b0"
    },
    {
      "cmd": "set_print_orientation",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_print_orientation"
    },
    "down": {
      "description": "A direction (any length) in the body's own coordinates pointing down onto the bed, e.g. [0, 0, 1] to print the body upside down",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "face": {
      "description": "A planar face of the body at the marker by its topological name",
      "type": "string"
    },
    "uid": {
      "description": "The body (a solid or mesh body) (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_print_orientation",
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

A body's print orientation

| Command | Fields | Result |
|---|---|---|
| `set_print_orientation` | `uid` (body), `face` (a planar face of the body at the marker by its topological name) or `down` ([x, y, z], any length; not both); neither takes the orientation away | `print_orientation` as the `bodies` query gives it (null when taken away); undo step `Set Print Orientation of Body1` / `Clear Print Orientation of Body1` unless nothing changes; it recomputes what `set_print_bed_face` recomputes: print-shaped and print-bridged holes and splits for the print bed |

## A body's print orientation

```json
{"cmd": "set_print_orientation", "uid": "F2.b0", "down": [0, 0, 1]}
→ {"print_orientation": {"down": [0.0, 0.0, 1.0]}}
{"cmd": "set_print_orientation", "uid": "F2.b0", "face": "F2:end(r{c1})"}
{"cmd": "set_print_orientation", "uid": "F2.b0"}
```

The application: the Make tab's body card shows and sets it (**On the
bed**, **Lay Flat**, [app/COMMANDS.md](../../../../app/COMMANDS.md)); the
Browser's tooltip of a body with a direction says *Printed with a chosen
side down*. MCP: `set_print_orientation` and the 3D printing guide.

## Simulation: print strength

Its print values come from the first body's print settings (the
`print_settings` levels: body, occurrence, component, plate, the
design's): `layer_height`, `extrusion_width` (a percentage of the
nozzle's diameter turned into mm; 0, automatic, gives none),
`perimeters`, `top_solid_layers`, `bottom_solid_layers`, `fill_density`
and `fill_pattern`. The build direction is up from the bed of the body's
print orientation (`set_print_orientation`), in the design's axes, else
+Z. Every body of the study takes them; a body whose own values differ
from them keeps the study from being solved, and the check names it. The
study's own `print` part sets any of them instead:

```json
{"cmd": "add_simulation_study", "kind": "print_strength", "bodies": ["F1.b0"],
 "print": {"layer_height": 0.2, "infill_density": 30, "infill_pattern": "gyroid",
           "build_direction": [0, 0, 1], "shear_strength_z": 15}}
```
