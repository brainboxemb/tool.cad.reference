{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_datum_screen_size",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_datum_screen_size.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_datum_screen_size.json)

Feature definitions \> construction\_plane, construction\_axis, construction\_point \> Display size and Keep Screen Size

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_datum_screen_size.json)

## Native command JSON Schema

Draws a construction plane or axis at a size on the screen whatever the zoom (on), or in millimeters again (off); only the drawing changes, its display size is kept. Its reference: model\_reference \{"command": "set\_datum\_screen\_size"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_datum_screen_size" ` | Yes |  |  |
| ` on ` | ` boolean ` | Yes | true: a size on the screen; false: its size in millimeters |  |
| ` uid ` | ` string ` | Yes | The construction plane or axis | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_datum_screen_size",
    "on": true,
    "uid": "F3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draws a construction plane or axis at a size on the screen whatever the zoom (on), or in millimeters again (off); only the drawing changes, its display size is kept. Its reference: model_reference {\"command\": \"set_datum_screen_size\"}.",
  "examples": [
    {
      "cmd": "set_datum_screen_size",
      "on": true,
      "uid": "F3"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_datum_screen_size"
    },
    "on": {
      "description": "true: a size on the screen; false: its size in millimeters",
      "type": "boolean"
    },
    "uid": {
      "description": "The construction plane or axis",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid",
    "on"
  ],
  "title": "set_datum_screen_size",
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
| `set_datum_screen_size` | `uid` (a construction plane or axis), `on` (true: drawn at a size on the screen; false: in millimetres) | undo step `Keep Screen Size Plane1` / `Model Size Plane1` unless nothing changes; nothing recomputed |

#### Feature definitions > construction_plane, construction_axis, construction_point > Display size and Keep Screen Size

- `set_datum_screen_size` changes only the drawing: the datum, what
  sketches and features use, and its `display_size` (the size it is drawn
  at when the switch goes off again) stay as they are; the `drawn` extent
  is still the size in millimetres. It is off for every feature until
  set. The design file keeps it on the feature (`"screen_size": true`,
  left out when off; another value is refused, one on another feature type
  reads without it), a copy of the feature keeps it, deleting the feature
  forgets it, a design comparison lists it as a `screen_size` change and
  an exported script sets it with `set_datum_screen_size`. Code:
  `Document::set_datum_screen_size`, `DocState::datum_screen_sizes`.

## Datum queries: datums and datum

A coordinate system's or a joint origin's datum is a plane with its frame.
Where a feature wants a line or a point, a joint origin also gives its z axis
through its origin, and its origin; a coordinate system does not.
`display_size` is set by `set_datum_display_size` ([Display size of
planes and axes](app-and-agents.md#display-size-of-planes-and-axes))
or with the feature, `screen_size` by `set_datum_screen_size` ([Display
size and Keep Screen Size](#display-size-and-keep-screen-size)).
