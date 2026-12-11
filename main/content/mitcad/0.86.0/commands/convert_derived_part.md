{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "convert_derived_part",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/convert_derived_part.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/convert_derived_part.json)

Convert to Features

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/convert_derived_part.json)

## Native command JSON Schema

Convert to Features: a derived part becomes features of its own. Result: check, component, features (uid, name), history, bodies, rewritten. Its reference: model\_reference \{"command": "convert\_derived\_part"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "convert_derived_part" ` | Yes |  |  |
| ` check ` | ` boolean ` | No | Only check: nothing changes, the answer says what it would make (or the refusal why not) | default: ` false ` |
| ` component ` | ` string ` | No | Instead of feature: the part's component (C2), its derived part | pattern: ` "^C[0-9]+$" ` |
| ` feature ` | ` string ` | No | The derived\_part feature | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "convert_derived_part",
    "feature": "F1"
  },
  {
    "check": true,
    "cmd": "convert_derived_part",
    "component": "C1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Convert to Features: a derived part becomes features of its own. Result: check, component, features (uid, name), history, bodies, rewritten. Its reference: model_reference {\"command\": \"convert_derived_part\"}.",
  "examples": [
    {
      "cmd": "convert_derived_part",
      "feature": "F1"
    },
    {
      "check": true,
      "cmd": "convert_derived_part",
      "component": "C1"
    }
  ],
  "properties": {
    "check": {
      "default": false,
      "description": "Only check: nothing changes, the answer says what it would make (or the refusal why not)",
      "type": "boolean"
    },
    "cmd": {
      "const": "convert_derived_part"
    },
    "component": {
      "description": "Instead of feature: the part's component (C2), its derived part",
      "pattern": "^C[0-9]+$",
      "type": "string"
    },
    "feature": {
      "description": "The derived_part feature",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "convert_derived_part",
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

Convert to Features

| Command | Fields | Result |
|---|---|---|
| `convert_derived_part` | `feature` (the `derived_part`) or `component` (the part's component: its derived part); `check` (default false: with true nothing changes, the answer says what it would make, or the refusal why not) | `check`, `component`, `features` (`uid`, `name` of each new feature, in timeline order), `history` (false: the source's bodies have no history, the part became a plain body), `bodies` (each body of the part and the body that took its place), `rewritten` (the features whose references were rewritten, by name) |

## Copied features keep their names

A component copied with its history gives each copied feature its
source's name as it is, a chosen name (`ex_cut_dovetail`) and a generated
one (`Extrude3`) alike: a feature's name carries no mark of having been
chosen, so the copier takes it verbatim instead of numbering the copy
afresh. This holds for every caller of the shared history copier:
`paste_new`, `make_unique`, `insert_component` and Insert from Library
with `"link": false` (a design copied with its history), and the imports'
component copies (`add_component_copy`, `fill_component_copy`). Convert
to Features (`convert_derived_part`) copies the same way.

### BUILD: profile assemblies > derived_part

The first body of a placed part's component (named `Part<n>`). To make
it, the model:

- **Editing.**
  - The component can be activated and given features like any other
    component: a sketch on `F7:part(...)` and a hole, a cut.
  - Paste New copies the derived part with its own `parameters`. Move to
    Component, of its bodies and of its occurrence (another parent), keeps
    it.
  - Convert to Features (`convert_derived_part`, mitcad#1815) replaces it
    with its source's own features, every reference to it rewritten
    ([Convert to Features](#convert-to-features-mitcad1815)).
  - Results are cached by the source's digest, the row, the parameters'
    values and the ends; they are not kept in the result store (the
    source is evaluated again when the design opens).
  - `parameters` take lengths (a number is millimetres). A length outside
    the `build` block's limits is a warning of the feature (the commands
    refuse it).

## Convert to Features

A placed library part (a [`derived_part`](commands-2.md#derived_part), e.g. a BUILD
timber member or profile) is made of its source evaluated with its
configuration row and parameters; its section cannot be edited.
`convert_derived_part` replaces it in its component with the source's own
features, evaluated with the part's row and values, so that it can be
edited like any other part, **with the assembly kept as it is**. One undo
step, `Convert to Features`.

```json
{"cmd": "convert_derived_part", "component": "C3"}
{"cmd": "convert_derived_part", "feature": "F7", "check": true}
→ {"check": false, "component": "C3", "history": true,
   "features": [{"uid": "F21", "name": "Sketch4"}, {"uid": "F22", "name": "Extrude3"},
                {"uid": "F23", "name": "mount:end_a"}, ...],
   "bodies": {"F7.b0": "F22.b0"}, "rewritten": ["Joint2", "Constraint1", "Sketch5"]}
```
