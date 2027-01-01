{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.project_sketch_again",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.project_sketch_again.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.project_sketch_again.json)

Projections \> Project Sketch Again

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.project_sketch_again.json)

## Native command JSON Schema

Project Sketch Again: the linked projection of a whole earlier sketch (one projection per curve, also of another component's sketch through its occurrence) brought up to date with it: curves added to it are projected, curves whose projection stopped following are projected anew (ids, constraints and dimensions kept where they map), projections of curves it no longer has are taken out (entities something still uses stay as construction references). With replacement, another earlier sketch of the same component takes its place: its curves are mapped onto the projections by geometry; a projection that does not map for sure is taken out (unsure) and the curves nothing maps to are added. The occurrence link is kept; a sketch that projects the source through several occurrences needs occurrence. A later sketch, the sketch itself and a sketch that uses it are refused in words. One undo step. Result: sketch\_again \{source, added, updated, unchanged, missing, unsure\}, notes (counts) and warnings (constraints left on old geometry, curves kept as references, unsure curves, renamed regions later features use). Its reference: model\_reference \{"command": "sketch.project\_sketch\_again"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.project_sketch_again" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` source ` | ` string ` | Yes | The projected sketch (F\<n\>) |  |
| ` occurrence ` | ` string ` | No | The occurrence path the source is projected through, when the sketch projects it through several |  |
| ` replacement ` | ` string ` | No | Another earlier sketch of the same component to follow in its place (F\<n\>) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.project_sketch_again",
    "sketch": "F4",
    "source": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Project Sketch Again: the linked projection of a whole earlier sketch (one projection per curve, also of another component's sketch through its occurrence) brought up to date with it: curves added to it are projected, curves whose projection stopped following are projected anew (ids, constraints and dimensions kept where they map), projections of curves it no longer has are taken out (entities something still uses stay as construction references). With replacement, another earlier sketch of the same component takes its place: its curves are mapped onto the projections by geometry; a projection that does not map for sure is taken out (unsure) and the curves nothing maps to are added. The occurrence link is kept; a sketch that projects the source through several occurrences needs occurrence. A later sketch, the sketch itself and a sketch that uses it are refused in words. One undo step. Result: sketch_again {source, added, updated, unchanged, missing, unsure}, notes (counts) and warnings (constraints left on old geometry, curves kept as references, unsure curves, renamed regions later features use). Its reference: model_reference {\"command\": \"sketch.project_sketch_again\"}.",
  "examples": [
    {
      "cmd": "sketch.project_sketch_again",
      "sketch": "F4",
      "source": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.project_sketch_again"
    },
    "occurrence": {
      "description": "The occurrence path the source is projected through, when the sketch projects it through several",
      "type": "string"
    },
    "replacement": {
      "description": "Another earlier sketch of the same component to follow in its place (F<n>)",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "source": {
      "description": "The projected sketch (F<n>)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "source"
  ],
  "title": "sketch.project_sketch_again",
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

Projections > Project Sketch Again

| Command | Fields | Result |
|---|---|---|
| `sketch.project_sketch_again` | `sketch` (the sketch with the projection); `source` (the projected sketch); `replacement` (optional: another earlier sketch of the same component as `source`, followed in its place); `occurrence` (optional: the occurrence path the source is projected through, `""` for the sketch's own component) | the editing commands' fields and `sketch_again`: `source` (the sketch followed now), `added` (`{source, entities}` by the source's curve), `updated` and `missing` (`{source, carried, kept, left}` as `sketch.project_again` lists them), `unchanged` and `unsure` (curve ids); `notes` and `warnings` (below); one undo step (`Project Sketch Again in Sketch3`) |

### Projections > Project Sketch Again

```json
{"cmd": "sketch.project_sketch_again", "sketch": "F4", "source": "F1",
 "replacement": "F2", "occurrence": "O1"}
```
