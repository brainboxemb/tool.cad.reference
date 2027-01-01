{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.clean_up_projections",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.clean_up_projections.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.clean_up_projections.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.clean_up_projections.json)

## Native command JSON Schema

Removes duplicate and overlapping projected curves. Its reference: model\_reference \{"command": "sketch.clean\_up\_projections"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.clean_up_projections" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` merge ` | ` boolean ` | No | Also lines on or overlapping a collinear one | default: ` true ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.clean_up_projections",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes duplicate and overlapping projected curves. Its reference: model_reference {\"command\": \"sketch.clean_up_projections\"}.",
  "examples": [
    {
      "cmd": "sketch.clean_up_projections",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.clean_up_projections"
    },
    "merge": {
      "default": true,
      "description": "Also lines on or overlapping a collinear one",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch.clean_up_projections",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.clean_up_projections` | `merge` (default true: also lines on or overlapping a collinear one) | as other edits, and `cleaned` (`[{"curve", "kept", "how", "link"}]`; `how`: `same`, `on` or `joined`; `link`: the source the removed curve followed when the kept one does not) and `warnings` (what it removed, links lost, regions later features use that change their names); undo step `Clean Up Projections in Sketch1`; see [Clean Up Projections](sketch-projections.md#clean-up-projections) |

### Projections > Clean Up Projections

`sketch.clean_up_projections` (`sketch/cleanup.rs`) tidies projected
(reference) curves; nothing else does it automatically across projections,
since two projections that coincide at one time may differ after a change
(the region finder counts coincident curves once, so they make no slivers):

- a curve the same as another (either way round, its own points or shared)
  goes; the lower id stays, which keeps the regions' names;

- with `merge`, a line on a longer collinear one goes, and two collinear
  lines that overlap and follow no source become one (the lower id, from
  the outer ends);

- constraints, dimensions and other curves that used the removed curve or
  its points use the kept curve and its points there; constraints that
  then say nothing (a curve parallel to itself) go; a curve a pattern, an
  offset or a text uses stays;

- a kept curve follows its own projection's source only (`link` in
  `cleaned`, and a warning): a merged curve is not split again when the
  sources differ;

- a region whose name changes (names are made of curve ids) and that a
  later feature uses is a warning; the whole is one undo step, and it is
  refused when there is nothing to clean up. A feature uses a region of
  this sketch when it takes it as a profile or names a face or an edge made
  from it; a region of another sketch with the same name does not count
  (`sketch_region_uses.rs`), here and in the two commands below.
