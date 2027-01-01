{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_isolation",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_isolation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_isolation.json)

Visibility and display

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_isolation.json)

## Native command JSON Schema

Isolates the view to bodies and occurrences; none (an empty list) shows everything again. Its reference: model\_reference \{"command": "set\_isolation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_isolation" ` | Yes |  |  |
| ` items ` | ` array ` of (` object `) | No | What stays shown | default: ` [] ` |


### Structure: ` items `

- ` Array item ` — ` object `
    - ` body ` — ` string `: A body (its uid, F2.b0); pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" `
    - ` occurrence ` — ` string `: The occurrence that places the body ("" for the root's), or without body an occurrence by its path from the root (O1/O4)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_isolation",
    "items": [
      {
        "body": "F2.b0"
      },
      {
        "occurrence": "O1"
      }
    ]
  },
  {
    "cmd": "set_isolation",
    "items": []
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Isolates the view to bodies and occurrences; none (an empty list) shows everything again. Its reference: model_reference {\"command\": \"set_isolation\"}.",
  "examples": [
    {
      "cmd": "set_isolation",
      "items": [
        {
          "body": "F2.b0"
        },
        {
          "occurrence": "O1"
        }
      ]
    },
    {
      "cmd": "set_isolation",
      "items": []
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_isolation"
    },
    "items": {
      "default": [],
      "description": "What stays shown",
      "items": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "description": "A body (its uid, F2.b0)",
            "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence that places the body (\"\" for the root's), or without body an occurrence by its path from the root (O1/O4)",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_isolation",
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

Visibility and display

| Command | Fields | Result |
|---|---|---|
| `set_isolation` | `items`: `{"body": "F3.b0", "occurrence": "O1"}` (a body, in the occurrence that places it, none for the root's) or `{"occurrence": "O1/O4"}` (an occurrence by its path); none: unisolate | undo step `Isolate 2 item(s)` / `Unisolate`; an occurrence that is not there is refused |

### Sketch commands > Where a repeated sketch was made

A component placed several times has one set of sketches, which the
application draws at one of its occurrences: where the sketch was made
(app/COMMANDS.md "A finished sketch stays where it was made"). A sketch
whose plane or projections use another component's geometry finds that
occurrence through its links (the timeline's `geometry_links`). For a
sketch without links (on an origin plane, on its own component's face)
the model keeps it, as display state saved with the design:

- `occurrence`: the occurrence path from the root (`O2`, `O1/O4`, as
  `set_isolation` names occurrences) that leads to the sketch's
  component, each occurrence placed in the one before it; empty or left
  out: none kept. A root's sketch takes only an empty one.

### Body geometry in a sketch's plane > Out of the plane

The visible bodies are those the view shows: a body hidden by its light
bulb or by one of an occurrence above it is left out, and so is one that
Isolate (`set_isolation`) leaves out of the view, the sketch's own
component's included when the isolation leaves it out. Isolate and
Unisolate change the bodies looked at, so the
[key](#the-key-of-a-sketchs-body-geometry) too.

### Import and export > Export of the visible bodies

Visible means shown by the eyes and by Isolate: while something is
isolated (`set_isolation`, kept in the design), a placement counts only
when the isolation shows it too (the body isolated at that occurrence
path, or the path inside an isolated occurrence), as the view draws it;
a body isolated at one placement of its component is written at that
placement only. An isolation that leaves nothing shown is refused as
`there are no visible bodies to export`. Without `visible` the isolation
changes nothing: every body is written. The `instances` query with
`"shown": true` lists the same placements (`Document::shown_instances`),
which File › Export counts as Visible bodies and which its web page and
glTF types write.

### Visibility and display > New content under hidden parents

**New content joins an active isolation.** An isolation (`set_isolation`,
the document's `display.isolated`) hides the same way: the same commands
add what they made to it when it would leave it out.

## Simulation: a component placed repeatedly

- **Bodies in commands.** `add_simulation_study` and
  `edit_simulation_study` take each of `bodies` as before (a uid or a
  name: in the file form without `occurrence`, placed by its component's
  first placement) or as `{"body": "F1.b0", "occurrence": "O2"}` (as
  `set_isolation` takes a body): the body by uid or name, the occurrence
  path from the root by uids (`"O1/O4"`) or names (`"Arm:1/Screw:2"`),
  kept as the study body's `occurrence` (uids). An occurrence that is not
  there is refused (`there is no occurrence …`); a path that does not
  end in the body's component is refused (`<study>: body … is not in the
  component that its occurrence places`), and so is one body twice in the
  same placement (`<study>: body … is listed more than once in the same
  placement`; a body given without a path is in its first placement, so
  `"F1.b0"` and `{"body": "F1.b0", "occurrence": "O1"}` are the same
  placement when `O1` is the first).
