{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "activate_component",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/activate_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/activate_component.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/activate_component.json)

## Native command JSON Schema

Makes a component the active one, which new features go into. Result: component; with opening also previous. Its reference: model\_reference \{"command": "activate\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "activate_component" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component: its uid (C2; C0 the root) or name |  |
| ` opening ` | ` boolean ` | No | As the document opens: no undo step, no new revision, nothing recomputed | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "activate_component",
    "component": "C2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a component the active one, which new features go into. Result: component; with opening also previous. Its reference: model_reference {\"command\": \"activate_component\"}.",
  "examples": [
    {
      "cmd": "activate_component",
      "component": "C2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "activate_component"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "opening": {
      "default": false,
      "description": "As the document opens: no undo step, no new revision, nothing recomputed",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "activate_component",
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

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `activate_component` | `component` (uid or name; `C0` the root), `opening` (default false: one undo step; true: as the document opens, with no undo step and no new revision, see [Activating and renaming components](#activating-and-renaming-components)) | `component`; with `opening` also `previous`, the component that was active |

#### Components and occurrences > Component commands and queries > Activating and renaming components

- **Activating.** `activate_component` makes a component the active one:
  new features, components and occurrences go into it (undo step
  `Activate Bracket`; nothing when it is active already). Refused: a
  linked component, a component of a design linked with its components
  (``… is linked from …; it changes only with that file``) and the
  assembly around a design edited in place.

### Joints > Joints in library designs

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A design linked with its
components](linked-designs.md#a-design-linked-with-its-components),
for library parts:

- **Script-built designs.** A library's generator makes such a design
  with commands alone, in a script (`run_script`, `mitcad-cli run`):
  `create_component` for each part (with its `transform`), the part's
  features while it is active, `activate_component` of `C0`,
  `ground_occurrence`, and `add_joint` with its `kind`, origins on the
  parts (`{"occurrence": "Lid:1", "geometry": {"point": [0, 0, 0]}}`) and
  `limits`; an `expect` of the `joints` query checks that it holds.

## Remove Component: remove_component

- **The active component.** Where every placement of the active component is
  ended, the root becomes active, and `activate_component` refuses such a
  component (`Plate is removed at this point of the timeline; …`).
