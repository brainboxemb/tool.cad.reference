{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "paste_components",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/paste_components.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/paste_components.json)

Components copied into another design \> paste\_components

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/paste_components.json)

## Native command JSON Schema

Paste New of components the copy\_components query copied from another design: independent copies in the active component, at the timeline marker, with their nested components, names, placements, features and parameters, placed in the active component's coordinates as they were in the copied design's. A component placed more than once stays one component. No link. One undo step. Result: components (each component, occurrence, name), component (the active one); link\_messages say what the copy does not have. Its reference: model\_reference \{"command": "paste\_components"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "paste_components" ` | Yes |  |  |
| ` copied ` | ` object ` | Yes | The copy as the copy\_components query gives it, unchanged |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "paste_components",
    "copied": {
      "design": "…",
      "names": [
        "Slide:1"
      ]
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Paste New of components the copy_components query copied from another design: independent copies in the active component, at the timeline marker, with their nested components, names, placements, features and parameters, placed in the active component's coordinates as they were in the copied design's. A component placed more than once stays one component. No link. One undo step. Result: components (each component, occurrence, name), component (the active one); link_messages say what the copy does not have. Its reference: model_reference {\"command\": \"paste_components\"}.",
  "examples": [
    {
      "cmd": "paste_components",
      "copied": {
        "design": "…",
        "names": [
          "Slide:1"
        ]
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "paste_components"
    },
    "copied": {
      "description": "The copy as the copy_components query gives it, unchanged",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "copied"
  ],
  "title": "paste_components",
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

Components copied into another design > paste_components

| Command | Fields | Result |
| --- | --- | --- |
| `paste_components` | `copied` (the answer of `copy_components`, unchanged) | `components` (each `component`, `occurrence`, `name`), `component` (the active one), `link_messages` (the copy's `notes`, and what else was left out); undo step `Paste New Slide` or `Paste New 2 Components` |

## Mass property overrides

- **Copies without the link.** `paste_new`, `paste_components` and
  `insert_component` or a library insert with `link` false make components
  without a link. What a link gave them is written into `mass_overrides` as
  the copy's own, this design's own override of the same target first. The
  override of a component that came in flat is then the component's when
  the component holds no other bodies, else the body's when it stands for one;
  one of several of its bodies is left out, and `link_messages` says so.
  The same is done when the linked component is deleted and components of
  its design stay placed, shared by a `paste_new` of it.

### Commands > paste_bodies

- In the application: Copy on body and component rows of the Browser and
  on bodies and components selected in the view, Paste on the active
  component's row or over empty space in the view, in any design window
  ([app/COMMANDS.md](../../../../app/COMMANDS.md), "Copy and Paste of
  bodies between designs"). A copy of chosen parts with their history is
  `insert_component` with `link: false` and `parts` ([A copy of chosen
  parts of a design](#a-copy-of-chosen-parts-of-a-design)); components with
  their history go with
  [`paste_components`](#components-copied-into-another-design).

## Components copied into another design

Paste New of components from another design: the query
`copy_components` takes them with their history, the command
`paste_components` makes independent copies of them. The visible bodies
alone: [`copy_bodies`](#copy_bodies) and [`paste_bodies`](#paste_bodies).

### Components copied into another design > paste_components

```json
{"cmd": "paste_components", "copied": {"design": "…", "names": ["Slide:1"]}}
```
