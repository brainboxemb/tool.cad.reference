{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.freeze_projection",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.freeze_projection.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.freeze_projection.json)

Geometry of other components \> Assembly projections and Freeze Projection

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.freeze_projection.json)

## Native command JSON Schema

Freeze Projection: the linked projections and assembly projections that list any of the entities no longer follow their sources; all their entities stay where they are, reference geometry with the Fix constraint. Result: frozen, linked, assembly. Its reference: model\_reference \{"command": "sketch.freeze\_projection"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.freeze_projection" ` | Yes |  |  |
| ` entities ` | ` array ` of (` string `) | Yes | Curves and points of the projections (c\<n\>, p\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.freeze_projection",
    "entities": [
      "c4"
    ],
    "sketch": "F2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Freeze Projection: the linked projections and assembly projections that list any of the entities no longer follow their sources; all their entities stay where they are, reference geometry with the Fix constraint. Result: frozen, linked, assembly. Its reference: model_reference {\"command\": \"sketch.freeze_projection\"}.",
  "examples": [
    {
      "cmd": "sketch.freeze_projection",
      "entities": [
        "c4"
      ],
      "sketch": "F2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.freeze_projection"
    },
    "entities": {
      "description": "Curves and points of the projections (c<n>, p<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "entities"
  ],
  "title": "sketch.freeze_projection",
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
| `sketch.freeze_projection` | `sketch`; `entities` (curves and points of the projections, `c<n>`, `p<n>`) | the sketch edit's report with `frozen`, `linked` and `assembly` (how many of each went); one undo step `Freeze Projection in <sketch>`, which Undo takes back |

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

- **`sketch.freeze_projection`**: every linked projection and assembly
  projection that lists one of `entities` does not follow its source from
  then on; all their entities stay where they are, reference geometry with
  the Fix constraint (`fixed`), so the sketch's shape and what uses it
  stay. Refused when none of them follows a source (`nothing to freeze:
  none of the selected entities follows a source`) or an entity does not
  exist.
