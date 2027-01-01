{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_datum_display_offset",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_datum_display_offset.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_datum_display_offset.json)

Feature definitions \> construction\_plane, construction\_axis, construction\_point \> Display size and Keep Screen Size

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_datum_display_offset.json)

## Native command JSON Schema

Moves a construction plane's drawing within its plane; only the drawing changes. It keeps the shift when what the plane is made from moves. Its reference: model\_reference \{"command": "set\_datum\_display\_offset"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_datum_display_offset" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The construction plane | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` offset ` | ` array \| null ` | No | mm along the plane's x and y axes from where it is fitted; null or left out: back there | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` offset `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_datum_display_offset",
    "offset": [
      40,
      -10
    ],
    "uid": "F3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a construction plane's drawing within its plane; only the drawing changes. It keeps the shift when what the plane is made from moves. Its reference: model_reference {\"command\": \"set_datum_display_offset\"}.",
  "examples": [
    {
      "cmd": "set_datum_display_offset",
      "offset": [
        40,
        -10
      ],
      "uid": "F3"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_datum_display_offset"
    },
    "offset": {
      "description": "mm along the plane's x and y axes from where it is fitted; null or left out: back there",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "uid": {
      "description": "The construction plane",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_datum_display_offset",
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

Feature definitions > construction_plane, construction_axis, construction_point > Display size and Keep Screen Size

| Command | Fields | Result |
|---|---|---|
| `set_datum_display_offset` | `uid` (a construction plane), `offset` (`[x, y]`, mm along the plane's `x_axis` and `y_axis` from the middle of where it is fitted, each at most 1 000 000 either way; null, left out or `[0, 0]`: back there) | undo step `Move Plane1` unless nothing changes; nothing recomputed; another feature is refused (`Axis1 has no display position: …`) |

### Visibility and display > Display size of planes and axes

| Command | Fields | Result |
|---|---|---|
| `set_datum_display_size` | `uid` (a construction plane or axis), `size` (mm, greater than 0 and at most 1 000 000; a plane's also `[width, height]`; null or left out: drawn fitted to what it is made from, or at the default size), `offset` (optional, a plane's: its shift set in the same step, as [`set_datum_display_offset`](construction-measure.md#display-size-and-keep-screen-size) takes it; null: none; left out: as it is) | undo step `Resize Plane1` / `Resize Axis1`, `Reset Size and Position Plane1` with both null; other features, construction points among them, are refused (`Point1 has no display size: …`) |
