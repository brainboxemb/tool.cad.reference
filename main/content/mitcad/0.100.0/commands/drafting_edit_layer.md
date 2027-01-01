{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_edit_layer",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_edit_layer.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_edit_layer.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_edit\_layer\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_edit_layer.json)

## Native command JSON Schema

Changes a layer of a drawing's 2D drafting (mitcad#4743) in one undo step: the fields given, checked all first. Layer 0 keeps its name; the current layer is not frozen and a frozen layer is not made current. A change of its state (not of its name or description) can be taken back with drafting\_layer\_previous. Result: drawing, layer. Its reference: model\_reference \{"command": "drafting\_edit\_layer"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_edit_layer" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` layer ` | ` string ` | Yes | A layer, by name (any case) or handle |  |
| ` color ` | ` integer ` \| ` string ` | No | A color: 1 to 255 (the standard index colors), "#rrggbb" (a true color); for an entity also 256 (by layer) or 0 (by block) |  |
| ` current ` | ` boolean ` | No | Make it the current layer |  |
| ` description ` | ` string ` | No |  |  |
| ` frozen ` | ` boolean ` | No | Its entities neither drawn nor regenerated |  |
| ` linetype ` | ` string ` | No | A line type the drawing has loaded, by name or handle |  |
| ` lineweight ` | ` integer ` | No | A line weight in hundredths of a millimeter, one of 0, 5, 9, 13, 15, 18, 20, 25, 30, 35, 40, 50, 53, 60, 70, 80, 90, 100, 106, 120, 140, 158, 200, 211; -3 the default; for an entity also -1 (by layer) or -2 (by block) |  |
| ` locked ` | ` boolean ` | No | Its entities drawn faded, snapped to, not edited |  |
| ` name ` | ` string ` | No | A new name |  |
| ` on ` | ` boolean ` | No | Its entities drawn |  |
| ` plot ` | ` boolean ` | No | Its entities plotted |  |
| ` plot_style ` | ` string ` | No | Its named plot style, by name, in a drawing of named plot styles (mitcad#5225; a name the drawing lacks is added); empty for none |  |
| ` transparency ` | ` integer ` | No | Its transparency in percent (mitcad#5224) | minimum: ` 0 `; maximum: ` 90 ` |


### Structure: ` color `

- ` oneOf 1 ` — ` integer `: minimum: ` 0 `; maximum: ` 256 `
- ` oneOf 2 ` — ` string `: pattern: ` "^#[0-9a-fA-F]{6}$" `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_edit_layer",
    "color": 1,
    "drawing": "D1",
    "layer": "Walls",
    "linetype": "DASHED",
    "lineweight": 35
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a layer of a drawing's 2D drafting (mitcad#4743) in one undo step: the fields given, checked all first. Layer 0 keeps its name; the current layer is not frozen and a frozen layer is not made current. A change of its state (not of its name or description) can be taken back with drafting_layer_previous. Result: drawing, layer. Its reference: model_reference {\"command\": \"drafting_edit_layer\"}.",
  "examples": [
    {
      "cmd": "drafting_edit_layer",
      "color": 1,
      "drawing": "D1",
      "layer": "Walls",
      "linetype": "DASHED",
      "lineweight": 35
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_edit_layer"
    },
    "color": {
      "description": "A color: 1 to 255 (the standard index colors), \"#rrggbb\" (a true color); for an entity also 256 (by layer) or 0 (by block)",
      "oneOf": [
        {
          "maximum": 256,
          "minimum": 0,
          "type": "integer"
        },
        {
          "pattern": "^#[0-9a-fA-F]{6}$",
          "type": "string"
        }
      ]
    },
    "current": {
      "description": "Make it the current layer",
      "type": "boolean"
    },
    "description": {
      "type": "string"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "frozen": {
      "description": "Its entities neither drawn nor regenerated",
      "type": "boolean"
    },
    "layer": {
      "description": "A layer, by name (any case) or handle",
      "type": "string"
    },
    "linetype": {
      "description": "A line type the drawing has loaded, by name or handle",
      "type": "string"
    },
    "lineweight": {
      "description": "A line weight in hundredths of a millimeter, one of 0, 5, 9, 13, 15, 18, 20, 25, 30, 35, 40, 50, 53, 60, 70, 80, 90, 100, 106, 120, 140, 158, 200, 211; -3 the default; for an entity also -1 (by layer) or -2 (by block)",
      "type": "integer"
    },
    "locked": {
      "description": "Its entities drawn faded, snapped to, not edited",
      "type": "boolean"
    },
    "name": {
      "description": "A new name",
      "type": "string"
    },
    "on": {
      "description": "Its entities drawn",
      "type": "boolean"
    },
    "plot": {
      "description": "Its entities plotted",
      "type": "boolean"
    },
    "plot_style": {
      "description": "Its named plot style, by name, in a drawing of named plot styles (mitcad#5225; a name the drawing lacks is added); empty for none",
      "type": "string"
    },
    "transparency": {
      "description": "Its transparency in percent (mitcad#5224)",
      "maximum": 90,
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "layer"
  ],
  "title": "drafting_edit_layer",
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

#### `drafting_edit_layer`

```json
{"cmd": "drafting_edit_layer", "drawing": "D1", "layer": "Walls", "color": 1,
 "linetype": "DASHED", "lineweight": 35, "on": true, "frozen": false,
 "locked": false, "plot": true, "description": "Outer walls", "current": false}
```

- `layer` by name or handle; every other field optional, checked all
  before any is set: `name` (layer `0` keeps its), `color` (1 to 255 or
  `"#rrggbb"`), `linetype` (a loaded one by name or handle),
  `lineweight` (a standard weight or -3, the default), `on`, `frozen`,
  `locked`, `plot`, `description`, `current`.
- One undo step, `Edit layer Walls of Drawing1`. Answer: `drawing`,
  `layer`.
