{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sketch.set_diameter",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/sketch.set_diameter.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/sketch.set_diameter.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/sketch.set_diameter.json)

## Native command JSON Schema

Makes a radius dimension a diameter or a diameter a radius, in place; what uses its parameter keeps its value. Its reference: model\_reference \{"command": "sketch.set\_diameter"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_diameter" ` | Yes |  |  |
| ` dimension ` | ` string ` | Yes | The dimension (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` diameter ` | ` boolean ` | No | Diameter (true) or radius | default: ` true ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_diameter",
    "diameter": false,
    "dimension": "k3",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a radius dimension a diameter or a diameter a radius, in place; what uses its parameter keeps its value. Its reference: model_reference {\"command\": \"sketch.set_diameter\"}.",
  "examples": [
    {
      "cmd": "sketch.set_diameter",
      "diameter": false,
      "dimension": "k3",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.set_diameter"
    },
    "diameter": {
      "default": true,
      "description": "Diameter (true) or radius",
      "type": "boolean"
    },
    "dimension": {
      "description": "The dimension (k<n>)",
      "type": "string"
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
    "dimension"
  ],
  "title": "sketch.set_diameter",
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
| `sketch.set_diameter` | `dimension` (a `radius` or `diameter`), `diameter` (default true; false: a radius) | in place, driving or driven as it is; what uses its parameter keeps its value; undo step `Make Diameter in Sketch1` / `Make Radius in Sketch1` (see [Radius and diameter switched in place](#radius-and-diameter-switched-in-place-mitcad3213)) |

## Radius and diameter switched in place

GitHub mitcad/Mitcad#792. `sketch.set_diameter` makes a placed `radius`
dimension a `diameter` (`"diameter": true`, the default) or a `diameter` a
`radius` (`false`):

```json
{"cmd": "sketch.set_diameter", "sketch": "F1", "dimension": "k3", "diameter": false}
```

The dimension keeps its id, its curve (a circle or an arc), its `text`
position and whether it drives; the sketch keeps its size. One undo step,
`Make Diameter in Sketch1` or `Make Radius in Sketch1`; switching to what
it is already changes nothing; any other kind of dimension is refused ("the
dimension is not a radius or a diameter").
