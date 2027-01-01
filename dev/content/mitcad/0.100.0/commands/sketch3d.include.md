{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.include",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.include.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.include.json)

3D sketch commands \> Linked references of 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.include.json)

## Native command JSON Schema

Makes (or reuses) a source curve's reference curve. Its reference: model\_reference \{"command": "sketch3d.include"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.include" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` source ` | ` string \| object ` | Yes | The source curve: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |
| ` projected ` | ` boolean ` | No | Projected onto the sketch's plane | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.include",
    "sketch": "F2",
    "source": {
      "curve": "c3",
      "sketch": "F1"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes (or reuses) a source curve's reference curve. Its reference: model_reference {\"command\": \"sketch3d.include\"}.",
  "examples": [
    {
      "cmd": "sketch3d.include",
      "sketch": "F2",
      "source": {
        "curve": "c3",
        "sketch": "F1"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.include"
    },
    "projected": {
      "default": false,
      "description": "Projected onto the sketch's plane",
      "type": "boolean"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "source": {
      "description": "The source curve: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "source"
  ],
  "title": "sketch3d.include",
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

3D sketch commands > Linked references of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.include` | `source` (a curve), `projected` | `made` the reference curve, `reused` (true when the sketch had it); `Include` (`Project` when projected) |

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

#### Feature definitions > equation_curve > An equation curve through a Move or a projection, and a Pipe's near pass

- **Where the curve comes from.** A piece of a Sweep's or a Pipe's
  `path`, a Loft's rail or `centerline` is checked as a 3D Equation Curve
  when it is made from one (`path::equation_sources`): the curve itself
  (`{"feature": "F5"}`); a Move's moved curve (`{"feature": "F7"}`, a
  Move whose `curves` list it, copy or not, a Move of a Move too: each
  moved piece from the piece of the curve it moves, in the order of
  `curves`); or a curve of a planar sketch made by a linked projection of
  either of them (`sketch.project` with `{"feature": …}`, the path
  `{"sketch": …, "curves": [...]}`), also one a 3D sketch keeps in its
  planar records after `sketch3d.convert` (the path `{"spatial_sketch":
  …}`). A 3D sketch's own reference curve of the curve (`sketch3d.include`)
  is no path piece and is refused as such (`spatial_path::not_a_piece`).
  Each piece is checked as the feature reads it (moved, projected) with
  the source curve's tolerance; any other piece is not checked.
