{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.set_construction",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.set_construction.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.set_construction.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.set_construction.json)

## Native command JSON Schema

Makes curves construction curves or ordinary ones. Its reference: model\_reference \{"command": "sketch.set\_construction"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_construction" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes | The curves (c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` construction ` | ` boolean ` | No | Construction | default: ` true ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_construction",
    "curves": [
      "c3"
    ],
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes curves construction curves or ordinary ones. Its reference: model_reference {\"command\": \"sketch.set_construction\"}.",
  "examples": [
    {
      "cmd": "sketch.set_construction",
      "curves": [
        "c3"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.set_construction"
    },
    "construction": {
      "default": true,
      "description": "Construction",
      "type": "boolean"
    },
    "curves": {
      "description": "The curves (c<n>)",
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
    "curves"
  ],
  "title": "sketch.set_construction",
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

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.set_construction` | `curves`, `construction` (default true) | |

## Offset's Maintain Source Construction Mode

- Made again (`sketch.edit_offset`, a source change that makes a result
  vanish or come back, mitcad#1234): a result there before and after (the
  same id) and a corner arc between the same results keep their flag, also
  one `sketch.set_construction` changed; a result that comes back or is
  new takes its sources' flag then. A source's flag changed later does not
  change its results.

## Offset's Constrain to Source and Geometry Type

- The flag stays through a linked offset made again
  (`build_again` in `core/sketch/src/offset.rs`: a source change of an
  exact chain, `sketch.edit_offset`'s distance, `corners`, `flip` and
  `direction`): a curve made again with its id keeps the flag it had, a
  new one (a corner arc) gets it when every curve of the offset had it
  (and otherwise what `keep_construction` gives it, when on).
  The other side that `sketch.edit_offset` adds to an offset to one side
  (mitcad#3374) is construction geometry when every curve of the first is,
  and then leaves the outline's profiles as they were. This also keeps
  the flag of results set with `sketch.set_construction` after the offset
  was made. The record itself has no field of its own for it: the
  entities' flags are saved as before.
