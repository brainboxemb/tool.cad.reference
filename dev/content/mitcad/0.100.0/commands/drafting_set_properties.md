{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_set_properties",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_set_properties.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_set_properties.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_set\_properties\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_set_properties.json)

## Native command JSON Schema

Sets properties of entities of a drawing's model space, or with sheet of that sheet's paper space (mitcad#4743, the Properties palette), in one undo step: their layer, color, line type, line weight, line type scale, transparency and, in a drawing of named plot styles, plot style (mitcad#5217), and with entities of one kind their own rows (as drafting\_properties lists them, typed in the drawing's units). The entities are handles, or with selected the space's selection. Entities on a locked layer are refused. Result: handles (at most 1000), count. Its reference: model\_reference \{"command": "drafting\_set\_properties"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_set_properties" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` color ` | ` integer ` \| ` string ` | No | A color: 1 to 255 (the standard index colors), "#rrggbb" (a true color); for an entity also 256 (by layer) or 0 (by block) |  |
| ` geometry ` | ` object ` | No | The rows of entities of one kind by key (start, end, length, center, radius, diameter, start\_angle, end\_angle, at, height, rotation, text, width, ...), each as typed: lengths in the drawing's unit, points x,y |  |
| ` handles ` | ` array ` of (` string `) | No | Entities' handles (hexadecimal digits) | minItems: ` 1 ` |
| ` layer ` | ` string ` | No | A layer, by name (any case) or handle |  |
| ` linetype ` | ` string ` | No | ByLayer, ByBlock, or a line type the drawing has loaded, by name or handle |  |
| ` linetype_scale ` | ` number ` | No |  | exclusiveMinimum: ` 0 ` |
| ` lineweight ` | ` integer ` | No | A line weight in hundredths of a millimeter, one of 0, 5, 9, 13, 15, 18, 20, 25, 30, 35, 40, 50, 53, 60, 70, 80, 90, 100, 106, 120, 140, 158, 200, 211; -3 the default; for an entity also -1 (by layer) or -2 (by block) |  |
| ` plot_style ` | ` string ` | No | ByLayer, ByBlock or a named plot style of the drawing's table, in a drawing of named plot styles |  |
| ` selected ` | ` boolean ` | No | the space's selection instead of handles |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the entities of its paper space; left out, of the drawing's model space | minimum: ` 0 ` |
| ` transparency ` | ` string ` \| ` object ` | No | by\_layer, by\_block or \{alpha: 0 to 255\} |  |


### Structure: ` color `

- ` oneOf 1 ` — ` integer `: minimum: ` 0 `; maximum: ` 256 `
- ` oneOf 2 ` — ` string `: pattern: ` "^#[0-9a-fA-F]{6}$" `

### Structure: ` handles `

- ` Array item ` — ` string `

### Structure: ` transparency `

- ` oneOf 1 ` — ` string `: enum: ` ["by_layer", "by_block"] `
- ` oneOf 2 ` — ` object `
    - ` alpha ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 255 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_set_properties",
    "drawing": "D1",
    "handles": [
      "2A",
      "2B"
    ],
    "layer": "Walls",
    "linetype": "DASHED"
  },
  {
    "cmd": "drafting_set_properties",
    "drawing": "D1",
    "geometry": {
      "radius": "12.5"
    },
    "handles": [
      "2C"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets properties of entities of a drawing's model space, or with sheet of that sheet's paper space (mitcad#4743, the Properties palette), in one undo step: their layer, color, line type, line weight, line type scale, transparency and, in a drawing of named plot styles, plot style (mitcad#5217), and with entities of one kind their own rows (as drafting_properties lists them, typed in the drawing's units). The entities are handles, or with selected the space's selection. Entities on a locked layer are refused. Result: handles (at most 1000), count. Its reference: model_reference {\"command\": \"drafting_set_properties\"}.",
  "examples": [
    {
      "cmd": "drafting_set_properties",
      "drawing": "D1",
      "handles": [
        "2A",
        "2B"
      ],
      "layer": "Walls",
      "linetype": "DASHED"
    },
    {
      "cmd": "drafting_set_properties",
      "drawing": "D1",
      "geometry": {
        "radius": "12.5"
      },
      "handles": [
        "2C"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_set_properties"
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
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "geometry": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "The rows of entities of one kind by key (start, end, length, center, radius, diameter, start_angle, end_angle, at, height, rotation, text, width, ...), each as typed: lengths in the drawing's unit, points x,y",
      "type": "object"
    },
    "handles": {
      "description": "Entities' handles (hexadecimal digits)",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "layer": {
      "description": "A layer, by name (any case) or handle",
      "type": "string"
    },
    "linetype": {
      "description": "ByLayer, ByBlock, or a line type the drawing has loaded, by name or handle",
      "type": "string"
    },
    "linetype_scale": {
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "lineweight": {
      "description": "A line weight in hundredths of a millimeter, one of 0, 5, 9, 13, 15, 18, 20, 25, 30, 35, 40, 50, 53, 60, 70, 80, 90, 100, 106, 120, 140, 158, 200, 211; -3 the default; for an entity also -1 (by layer) or -2 (by block)",
      "type": "integer"
    },
    "plot_style": {
      "description": "ByLayer, ByBlock or a named plot style of the drawing's table, in a drawing of named plot styles",
      "type": "string"
    },
    "selected": {
      "description": "the space's selection instead of handles",
      "type": "boolean"
    },
    "sheet": {
      "description": "A sheet (from 0): the entities of its paper space; left out, of the drawing's model space",
      "minimum": 0,
      "type": "integer"
    },
    "transparency": {
      "description": "by_layer, by_block or {alpha: 0 to 255}",
      "oneOf": [
        {
          "enum": [
            "by_layer",
            "by_block"
          ],
          "type": "string"
        },
        {
          "properties": {
            "alpha": {
              "maximum": 255,
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "alpha"
          ],
          "type": "object"
        }
      ]
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_set_properties",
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

#### `drafting_set_properties`

```json
{"cmd": "drafting_set_properties", "drawing": "D1", "handles": ["2A", "2B"],
 "layer": "Walls", "color": 256, "linetype": "DASHED", "lineweight": -1,
 "linetype_scale": 0.5, "transparency": "by_layer"}
{"cmd": "drafting_set_properties", "drawing": "D1", "handles": ["2C"],
 "geometry": {"diameter": "25", "center": "10,20"}}
```

- The Properties palette's change of a selection (of `sheet`'s paper
  space, else the model space): `layer`, `color` (256 by layer, 0 by
  block, an index or `"#rrggbb"`), `linetype` (`ByLayer`, `ByBlock` or a
  loaded one), `lineweight` (-1 by layer, -2 by block, -3 the default or
  a standard weight), `linetype_scale`, `transparency` (`"by_layer"`,
  `"by_block"` or `{"alpha": 0…255}`); fields left out stay.
- `geometry` (entities of one type): their own values by key, each
  typed as the command line reads it (lengths in the drawing's unit,
  angles in its format, points `x,y`); the keys are those
  `drafting_properties` marks `editable` (every type's rows, the
  selection instead of `handles` and `plot_style`: "The Properties palette
  by entity kind" below).
- Refused for an entity on a locked layer. One undo step, `Change the
  properties of 2 entities of the model space of Drawing1`. Answer:
  `drawing`, `handles`.
