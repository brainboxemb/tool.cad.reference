{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_occurrence_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_occurrence_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_occurrence_visible.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_occurrence_visible.json)

## Native command JSON Schema

Shows or hides an occurrence, or makes its visibility follow a condition. Its reference: model\_reference \{"command": "set\_occurrence\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_occurrence_visible" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` expression ` | ` string ` | No | Instead of visible: a condition it is shown while it holds (Holes == 'Yes'); "" removes it |  |
| ` visible ` | ` boolean ` | No | Shown or hidden |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_occurrence_visible",
    "occurrence": "O1",
    "visible": false
  },
  {
    "cmd": "set_occurrence_visible",
    "expression": "w > 40 mm",
    "occurrence": "O1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Shows or hides an occurrence, or makes its visibility follow a condition. Its reference: model_reference {\"command\": \"set_occurrence_visible\"}.",
  "examples": [
    {
      "cmd": "set_occurrence_visible",
      "occurrence": "O1",
      "visible": false
    },
    {
      "cmd": "set_occurrence_visible",
      "expression": "w > 40 mm",
      "occurrence": "O1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_occurrence_visible"
    },
    "expression": {
      "description": "Instead of visible: a condition it is shown while it holds (Holes == 'Yes'); \"\" removes it",
      "type": "string"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    },
    "visible": {
      "description": "Shown or hidden",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "set_occurrence_visible",
  "type": "object",
  "x-mitcad-restrictions": [
    "One of visible and expression, not both.",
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
| `set_occurrence_visible` | `occurrence`, and `visible` or `expression` (one of the two): `expression` is a condition the occurrence is shown while it holds (`Holes == 'Yes'`, `w > 40 mm`), `""` removes it ([Bindings](core.md#bindings-values-from-expressions)) | none; undo step `Hide Plate:1` / `Show Plate:1`, with `expression` `Show Board:1 When` |

## Bindings: values from expressions

An occurrence's visibility takes a condition the same way:
[`set_occurrence_visible`](assemblies.md#component-commands-and-queries).

```json
{"cmd": "suppress_feature", "uid": "F3", "expression": "Holes == 'No'"}
{"cmd": "set_body_visible", "uid": "F2.b0", "expression": "Lid == 'Yes'"}
{"cmd": "set_occurrence_visible", "occurrence": "O1", "expression": "w > 40 mm"}
```

#### Components and occurrences > Component commands and queries > Undo steps, visibility and the design file

- **Showing and hiding.** `set_occurrence_visible` shows or hides an
  occurrence with what it contains. `visible` and `expression` are
  alternatives: both are refused (``` `visible` and `expression` are both
  given: give the value, or the expression it follows ```), and so is
  neither (`` set_occurrence_visible needs `visible` or `expression` ``).
  Setting the value by hand removes the condition in the same undo step
  (`Hide Board:1`); an empty `expression` removes it and keeps the value it
  gave (`Clear Show When of Board:1`); the same expression again is no
  undo step. The condition is checked when set and the visibility follows
  the parameters after every command ([Bindings: values from
  expressions](core.md#bindings-values-from-expressions)).

## Visibility and display

- Occurrences have `set_occurrence_visible`
  ([Components and occurrences](assemblies.md#components-and-occurrences)),
  joints `set_joint_shown`
  ([Joints drawn in the view by their eyes](assemblies.md#joints-drawn-in-the-view)),
  annotations their own light bulbs
  ([Measurement objects](construction-measure.md#measurement-objects)).

### Visibility and display > View › Show of the whole design

- A hidden kind is left out of the view in every component, linked ones
  included: `origins` the design's origin planes, axes and point and the
  joint origins, `planes` the construction planes, `axes` the construction
  axes and coordinate systems, `points` the construction points, `curves`
  the Intersection Curves and the other curve features drawn with the
  construction geometry, `planar_sketches` and `sketches_3d` the sketches,
  `surface_bodies` and `mesh_bodies` the bodies of those kinds (by the
  kernel's kind, the `bodies` query's `kind`: `sheet` and `mesh`), `joints`
  the frames of joints and as-built joints, `annotations` the design's
  annotations. A hidden surface or mesh body is not `visible` in the
  `instances` query and not `shown`: File › Export's Visible bodies leaves
  it out. No light bulb (`set_feature_visible`, `set_body_visible`,
  `set_occurrence_visible`, `set_origin_visible`) changes: showing the kind
  again shows what the light bulbs show.

### Visibility and display > Transparent bodies and occurrences

| Command | Fields | Result |
|---|---|---|
| `set_body_transparent` | `uid`, `transparent` | undo step `Make Body1 Transparent` / `Make Body1 Opaque`; the body must exist at the marker |
| `set_occurrence_transparent` | `occurrence` (uid, name or path, as for `set_occurrence_visible`), `transparent` | undo step `Make Bracket:1 Transparent` / `Make Bracket:1 Opaque` |
