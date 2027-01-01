{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "update_assembly_projections",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/update_assembly_projections.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/update_assembly_projections.json)

Geometry of other components \> Assembly projections and Freeze Projection

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/update_assembly_projections.json)

## Native command JSON Schema

Moves the entities of the design's assembly projections linked to an assembly to the curves its document gave (the assembly\_projection\_sources query of that assembly, its requests from this design's assembly\_projections query), one undo step; with repair, another file takes the place of a moved or missing assembly, refused unless every source is there under the same names. Result: updated, messages, label, kept. Its reference: model\_reference \{"command": "update\_assembly\_projections"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` assembly ` | ` string ` | Yes | The assembly's path as the projections record it |  |
| ` cmd ` | ` "update_assembly_projections" ` | Yes |  |  |
| ` file ` | ` string ` | Yes | The file the assembly's document was read from; with repair, the file that takes its place |  |
| ` sources ` | ` array ` of (` object `) | Yes | The sources array of assembly\_projection\_sources |  |
| ` base ` | ` string ` | No | The design's folder; left out: the design file's |  |
| ` repair ` | ` boolean ` | No | file takes the place of a moved or missing assembly | default: ` false ` |


### Structure: ` sources `

- ` Array item ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "assembly": "holder.mitcad",
    "cmd": "update_assembly_projections",
    "file": "/designs/holder.mitcad",
    "sources": []
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves the entities of the design's assembly projections linked to an assembly to the curves its document gave (the assembly_projection_sources query of that assembly, its requests from this design's assembly_projections query), one undo step; with repair, another file takes the place of a moved or missing assembly, refused unless every source is there under the same names. Result: updated, messages, label, kept. Its reference: model_reference {\"command\": \"update_assembly_projections\"}.",
  "examples": [
    {
      "assembly": "holder.mitcad",
      "cmd": "update_assembly_projections",
      "file": "/designs/holder.mitcad",
      "sources": []
    }
  ],
  "properties": {
    "assembly": {
      "description": "The assembly's path as the projections record it",
      "type": "string"
    },
    "base": {
      "description": "The design's folder; left out: the design file's",
      "type": "string"
    },
    "cmd": {
      "const": "update_assembly_projections"
    },
    "file": {
      "description": "The file the assembly's document was read from; with repair, the file that takes its place",
      "type": "string"
    },
    "repair": {
      "default": false,
      "description": "file takes the place of a moved or missing assembly",
      "type": "boolean"
    },
    "sources": {
      "description": "The sources array of assembly_projection_sources",
      "items": {
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "assembly",
    "file",
    "sources"
  ],
  "title": "update_assembly_projections",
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

Geometry of other components > Assembly projections and Freeze Projection

| Command | Fields | Result |
|---|---|---|
| `update_assembly_projections` | `assembly` (the assembly's path as the projections record it); `file` (the file the assembly's document was read from; with `repair`, the file that takes its place); `sources` (the `sources` of `assembly_projection_sources`); `repair` (default false); `base` (optional: the design's folder; left out, the design file's) | (command of the design) `updated` (sketches), `messages`, `label`, `kept`; one undo step `Update Assembly Projections`, none when nothing moved |

### Geometry of other components > Assembly projections and Freeze Projection

```json
{"cmd": "sketch.project", "sketch": "F4", "source": "F1:import(3)", "body": "F1.b0",
 "occurrence": "O5", "linked": true, "assembly_link": true}
{"cmd": "sketch.freeze_projection", "sketch": "F4", "entities": ["c7"]}
{"query": "assembly_projections", "base": "/designs", "design": "/designs/part.mitcad"}
{"query": "assembly_projection_sources", "requests": […], "check_names": false}
{"cmd": "update_assembly_projections", "assembly": "holder.mitcad",
 "file": "/designs/holder.mitcad", "sources": […], "repair": false}
```

An update goes in three steps: the design's `assembly_projections` query
says what each projection needs; the assembly's document answers it with
`assembly_projection_sources`; the design takes the answer with
`update_assembly_projections`.

- **`update_assembly_projections`**: the entities of every projection
  recorded with `assembly` follow the curves `sources` give, each the fresh
  curve of its kind most like it (as a linked projection follows its
  source); a vertex's point moves to where the vertex is. A source with a
  problem, or curves that find nothing like them, keep their last geometry
  with a line in `messages` (counted in `kept`). The file must be where
  `assembly` is followed to. With `repair`, `file` takes the place of a
  moved or missing assembly: the records take its path, in one undo step
  `Repair Assembly Projections`, refused as a whole (`the chosen file
  cannot take the place of the assembly: …`) unless every source is there,
  under the same names.
