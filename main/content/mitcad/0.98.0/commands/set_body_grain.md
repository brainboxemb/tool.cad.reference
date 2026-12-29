{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "set_body_grain",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/set_body_grain.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/set_body_grain.json)

A body's grain direction

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/set_body_grain.json)

## Native command JSON Schema

Sets the way a body's wood grain runs: a direction in the body's own coordinates (the coordinates of the component its shape is modeled in), kept as a unit vector; without along it is cleared and the grain runs along each face's longest side again (or along a Build panel's own Grain). Textures laid along the grain (the woods, plywoods and panels) follow it in the views, the renders and the exports: faces within 60 degrees of it take it, the faces across it show end grain. Nothing is recomputed; one undo step unless nothing changes. Result: grain (the body's own direction), null when cleared. Its reference: model\_reference \{"command": "set\_body\_grain"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_body_grain" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` along ` | ` array ` of (` number `) | No | A direction (any length) in the body's own coordinates the grain runs along, e.g. \[0, 1, 0\] | minItems: ` 3 `; maxItems: ` 3 ` |


### Structure: ` along `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "along": [
      0,
      1,
      0
    ],
    "cmd": "set_body_grain",
    "uid": "F2.b0"
  },
  {
    "cmd": "set_body_grain",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the way a body's wood grain runs: a direction in the body's own coordinates (the coordinates of the component its shape is modeled in), kept as a unit vector; without along it is cleared and the grain runs along each face's longest side again (or along a Build panel's own Grain). Textures laid along the grain (the woods, plywoods and panels) follow it in the views, the renders and the exports: faces within 60 degrees of it take it, the faces across it show end grain. Nothing is recomputed; one undo step unless nothing changes. Result: grain (the body's own direction), null when cleared. Its reference: model_reference {\"command\": \"set_body_grain\"}.",
  "examples": [
    {
      "along": [
        0,
        1,
        0
      ],
      "cmd": "set_body_grain",
      "uid": "F2.b0"
    },
    {
      "cmd": "set_body_grain",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "along": {
      "description": "A direction (any length) in the body's own coordinates the grain runs along, e.g. [0, 1, 0]",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "set_body_grain"
    },
    "uid": {
      "description": "The body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_body_grain",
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

A body's grain direction

| Command | Fields | Result |
|---|---|---|
| `set_body_grain` | `uid` (body), `along` ([x, y, z], any length, in the body's own coordinates); without `along` it is cleared | `grain`: the body's own direction after it (null when cleared); undo step `Set Grain Direction of Body1` / `Clear Grain Direction of Body1` unless nothing changes; it recomputes nothing |

### BUILD: profile assemblies > Classes

- `build_remove`, `build_upgrade`, `build_end_cap`, `build_panel_joint`,
  `add_casework`, `set_body_grain` and the queries are class `model`.

## A body's grain direction

```json
{"cmd": "set_body_grain", "uid": "F2.b0", "along": [0, 300, 0]}
→ {"grain": [0.0, 1.0, 0.0]}
{"cmd": "set_body_grain", "uid": "F2.b0"}
→ {"grain": null}
```

The application: the Appearance tool's **Grain** and **Grain Direction**
rows ([app/COMMANDS.md](../../../../app/COMMANDS.md), *Appearance tool:
grain direction*) send it in the tool's one undo step; the Browser's
tooltip of a body with one says *Grain along a chosen direction*. MCP:
`set_body_grain`.
