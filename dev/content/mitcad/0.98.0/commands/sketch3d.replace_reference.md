{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sketch3d.replace_reference",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/sketch3d.replace_reference.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/sketch3d.replace_reference.json)

3D sketch commands \> Linked references of 3D sketches

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/sketch3d.replace_reference.json)

## Native command JSON Schema

Points an attachment or a reference curve at another source of its kind. Its reference: model\_reference \{"command": "sketch3d.replace\_reference"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.replace_reference" ` | Yes |  |  |
| ` item ` | ` string ` | Yes | An attachment (k\<n\>) or a reference curve (c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` source ` | ` string \| object ` | Yes | The new source: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.replace_reference",
    "item": "k3",
    "sketch": "F2",
    "source": "origin"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Points an attachment or a reference curve at another source of its kind. Its reference: model_reference {\"command\": \"sketch3d.replace_reference\"}.",
  "examples": [
    {
      "cmd": "sketch3d.replace_reference",
      "item": "k3",
      "sketch": "F2",
      "source": "origin"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.replace_reference"
    },
    "item": {
      "description": "An attachment (k<n>) or a reference curve (c<n>)",
      "type": "string"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "source": {
      "description": "The new source: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "item",
    "source"
  ],
  "title": "sketch3d.replace_reference",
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

3D sketch commands > Linked references of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.replace_reference` | `item` (an attachment `k3`, a reference curve `c7` or an On Face relation `k4`), `source` | the record follows another source of the same kind (a point for an attachment, a curve the sketch has no record of yet for a reference curve, a face for an On Face relation); what uses it stays; refused with nothing changed when the new source is not eligible or the sketch does not solve with it; `Replace Reference` |

## Geometry a later feature moves

While a sketch edit holds the placements (`set_marker` with
`hold_placements`, [Where a sketch edit shows the
components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)),
a feature after the sketch, a joint or a Move, may move another component
relative to the sketch's. A linked projection of its geometry would have it
where it is before that feature, away from where it is shown. So, for the
two components' geometry only when such a feature moves one against the
other (by more than the model's tolerance):

- `sketch3d.add_point`, `sketch3d.add_line`, `sketch3d.add_arc` and
  `sketch3d.attach` refuse such a source; with `unlink_if_moved` true the
  source is left out, the point stays where the command gives it, and
  `notes` say so (`sketch3d.attach` then changes nothing).
  `sketch3d.include` and `sketch3d.replace_reference` refuse it.

#### 3D sketch commands > Editing 3D sketches > Editing in the application

Editing in the application (app/COMMANDS.md "3D sketch editing") sends
these commands as an API client would: a relation or a dimension added
from the selection (`sketch3d.add_constraint`, `sketch3d.add_dimension`
without `value`: at what it measures; several alignments merged into one
step), `sketch3d.set_dimension` and `sketch3d.set_driven` from the list,
`sketch3d.remove` of a relation, a dimension or the selection
(`dependents` once the user takes them), `sketch3d.fix`,
`sketch3d.detach`, `sketch3d.attach` and `sketch3d.replace_reference` with
a source picked in the view, and `sketch3d.drag` with `preview` while a
point, a curve (its points by one offset) or a tangent handle is dragged,
without it on release. Tests: `core/model-tests/api/src/sketch3d_tests.rs`
(`tangent_handles_curves_and_dimensions_are_edited`),
`core/model/src/spatial_sketch_tests.rs` (`a_dragged_tangent_handle_stays`)
and CLI `sketch3d_edit` (W2, W3 and W17 through the commands).
