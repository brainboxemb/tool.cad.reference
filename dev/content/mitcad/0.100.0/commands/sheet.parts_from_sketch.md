{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet.parts_from_sketch",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sheet.parts_from_sketch.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sheet.parts_from_sketch.json)

Insert Sheet Parts

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sheet.parts_from_sketch.json)

## Native command JSON Schema

Insert Sheet Parts: each chosen closed profile of a source sketch (an outline with its holes; a Face's profiles) becomes a sheet part in a component of its own, placed where the drawing has it: in it a sketch of its loops, Sheet Rules whose thickness is the layer's shared parameter Thickness\_\<layer\> (group Sheet Parts), the material on the component and a Face; bend lines inside a part are construction lines of its sketch, each folded with a Fold (refused on a Laser Sheet part). Parts of one shape (turned, moved or mirrored within 0.01 mm) and settings, without bend lines, are occurrences of one component unless same\_shapes is false. keep\_layout adds a cut sheet with each part where the drawing has it (a folded part's blank) and a CAM nest of the flat parts of each thickness with the same places. The source sketch is hidden. One undo step (with with\_source\_step one with the source sketch's own). Result: components (component, name, layer, sketch, rules, face, body, folds, thickness, parameter, occurrences), parts, parameters, layout (cut\_sheet, width, height, margin, parts, nests), source, warnings. Its reference: model\_reference \{"command": "sheet.parts\_from\_sketch"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sheet.parts_from_sketch" ` | Yes |  |  |
| ` profiles ` | ` array ` of (` object `) | Yes | The chosen profiles | minItems: ` 1 ` |
| ` sketch ` | ` string ` | Yes | The source sketch (sheet.insert\_source's) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` bend_lines ` | ` array ` of (` object `) | No | Straight lines of the source sketch inside parts, each folded |  |
| ` bend_radius ` | ` number \| string ` | No | The inside bend radius of parts whose layer gives none; the thickness when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` keep_layout ` | ` boolean ` | No | A cut sheet and nests with the parts where the drawing has them | default: ` false ` |
| ` layers ` | ` array ` of (` object `) | No | Settings by layer |  |
| ` layout_margin ` | ` number ` | No | The room round the parts on the layout's sheet, mm; 10 when left out |  |
| ` material ` | ` string ` | No | The material of parts whose layer gives none |  |
| ` process ` | ` string ` | No | The sheet process of the parts' rules; left out, the material decides (wood and plastics are Laser Sheet, which does not fold) | enum: ` ["metal", "board", "laser_sheet"] ` |
| ` same_shapes ` | ` boolean ` | No | Parts of one shape as occurrences of one component | default: ` true ` |
| ` texts ` | ` array ` of (` object `) | No | The drawing's texts as sheet.insert\_source answers them (\{text, at, layer\}): a part is named by the text inside it |  |
| ` thickness ` | ` number \| string ` | No | The thickness of parts whose layer gives none: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` with_source_step ` | ` boolean ` | No | One undo step with the source sketch's (when that is the last step) | default: ` false ` |


### Structure: ` bend_lines `

- ` Array item ` — ` object `
    - ` angle ` — ` number \| string `: The signed angle; 90 degrees when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
    - ` curve ` — ` string ` (required in this object): The line (c\<n\>)
    - ` stationary_side ` — ` string `: The side of the directed line that stays; left when left out; enum: ` ["left", "right"] `

### Structure: ` layers `

- ` Array item ` — ` object `
    - ` bend_radius ` — ` number \| string `: The inside bend radius; the thickness when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
    - ` material ` — ` string `: The material of its parts' components (an id of the material library)
    - ` name ` — ` string ` (required in this object): The layer's name
    - ` process ` — ` string `: The sheet process of the parts' rules; left out, the material decides (wood and plastics are Laser Sheet, which does not fold); enum: ` ["metal", "board", "laser_sheet"] `
    - ` thickness ` — ` number \| string `: The thickness of its parts: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")

### Structure: ` profiles `

- ` Array item ` — ` object `
    - ` layer ` — ` string `: Its layer: the settings of that layer in layers apply
    - ` material ` — ` string `: Its own material in place of its layer's
    - ` name ` — ` string `: Its component's name; the text inside it, else its layer and a number
    - ` region ` — ` string ` (required in this object): The profile's region key (r\{...\})
    - ` sketch ` — ` string `: The source sketch; the command's when left out; pattern: ` "^F(0\|[1-9][0-9]*)$" `
    - ` thickness ` — ` number \| string `: Its own thickness in place of its layer's: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")

### Structure: ` texts `

- ` Array item ` — ` object `
    - ` at ` — ` array ` of (` number `) (required in this object): Where it stands in the source sketch; minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` layer ` — ` string `: Its layer
    - ` text ` — ` string ` (required in this object): What it says

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sheet.parts_from_sketch",
    "keep_layout": true,
    "layers": [
      {
        "material": "plywood_birch",
        "name": "PLY10",
        "thickness": "10 mm"
      }
    ],
    "profiles": [
      {
        "layer": "PLY10",
        "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"
      }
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
  "description": "Insert Sheet Parts: each chosen closed profile of a source sketch (an outline with its holes; a Face's profiles) becomes a sheet part in a component of its own, placed where the drawing has it: in it a sketch of its loops, Sheet Rules whose thickness is the layer's shared parameter Thickness_<layer> (group Sheet Parts), the material on the component and a Face; bend lines inside a part are construction lines of its sketch, each folded with a Fold (refused on a Laser Sheet part). Parts of one shape (turned, moved or mirrored within 0.01 mm) and settings, without bend lines, are occurrences of one component unless same_shapes is false. keep_layout adds a cut sheet with each part where the drawing has it (a folded part's blank) and a CAM nest of the flat parts of each thickness with the same places. The source sketch is hidden. One undo step (with with_source_step one with the source sketch's own). Result: components (component, name, layer, sketch, rules, face, body, folds, thickness, parameter, occurrences), parts, parameters, layout (cut_sheet, width, height, margin, parts, nests), source, warnings. Its reference: model_reference {\"command\": \"sheet.parts_from_sketch\"}.",
  "examples": [
    {
      "cmd": "sheet.parts_from_sketch",
      "keep_layout": true,
      "layers": [
        {
          "material": "plywood_birch",
          "name": "PLY10",
          "thickness": "10 mm"
        }
      ],
      "profiles": [
        {
          "layer": "PLY10",
          "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"
        }
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "bend_lines": {
      "description": "Straight lines of the source sketch inside parts, each folded",
      "items": {
        "additionalProperties": false,
        "properties": {
          "angle": {
            "description": "The signed angle; 90 degrees when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          },
          "curve": {
            "description": "The line (c<n>)",
            "type": "string"
          },
          "stationary_side": {
            "description": "The side of the directed line that stays; left when left out",
            "enum": [
              "left",
              "right"
            ],
            "type": "string"
          }
        },
        "required": [
          "curve"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "bend_radius": {
      "description": "The inside bend radius of parts whose layer gives none; the thickness when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "cmd": {
      "const": "sheet.parts_from_sketch"
    },
    "keep_layout": {
      "default": false,
      "description": "A cut sheet and nests with the parts where the drawing has them",
      "type": "boolean"
    },
    "layers": {
      "description": "Settings by layer",
      "items": {
        "additionalProperties": false,
        "properties": {
          "bend_radius": {
            "description": "The inside bend radius; the thickness when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          },
          "material": {
            "description": "The material of its parts' components (an id of the material library)",
            "type": "string"
          },
          "name": {
            "description": "The layer's name",
            "type": "string"
          },
          "process": {
            "description": "The sheet process of the parts' rules; left out, the material decides (wood and plastics are Laser Sheet, which does not fold)",
            "enum": [
              "metal",
              "board",
              "laser_sheet"
            ],
            "type": "string"
          },
          "thickness": {
            "description": "The thickness of its parts: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          }
        },
        "required": [
          "name"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "layout_margin": {
      "description": "The room round the parts on the layout's sheet, mm; 10 when left out",
      "type": "number"
    },
    "material": {
      "description": "The material of parts whose layer gives none",
      "type": "string"
    },
    "process": {
      "description": "The sheet process of the parts' rules; left out, the material decides (wood and plastics are Laser Sheet, which does not fold)",
      "enum": [
        "metal",
        "board",
        "laser_sheet"
      ],
      "type": "string"
    },
    "profiles": {
      "description": "The chosen profiles",
      "items": {
        "additionalProperties": false,
        "properties": {
          "layer": {
            "description": "Its layer: the settings of that layer in layers apply",
            "type": "string"
          },
          "material": {
            "description": "Its own material in place of its layer's",
            "type": "string"
          },
          "name": {
            "description": "Its component's name; the text inside it, else its layer and a number",
            "type": "string"
          },
          "region": {
            "description": "The profile's region key (r{...})",
            "type": "string"
          },
          "sketch": {
            "description": "The source sketch; the command's when left out",
            "pattern": "^F(0|[1-9][0-9]*)$",
            "type": "string"
          },
          "thickness": {
            "description": "Its own thickness in place of its layer's: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          }
        },
        "required": [
          "region"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "same_shapes": {
      "default": true,
      "description": "Parts of one shape as occurrences of one component",
      "type": "boolean"
    },
    "sketch": {
      "description": "The source sketch (sheet.insert_source's)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "texts": {
      "description": "The drawing's texts as sheet.insert_source answers them ({text, at, layer}): a part is named by the text inside it",
      "items": {
        "additionalProperties": false,
        "properties": {
          "at": {
            "description": "Where it stands in the source sketch",
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "layer": {
            "description": "Its layer",
            "type": "string"
          },
          "text": {
            "description": "What it says",
            "type": "string"
          }
        },
        "required": [
          "text",
          "at"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "thickness": {
      "description": "The thickness of parts whose layer gives none: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "with_source_step": {
      "default": false,
      "description": "One undo step with the source sketch's (when that is the last step)",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "profiles"
  ],
  "title": "sheet.parts_from_sketch",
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

Insert Sheet Parts

| Command | Fields | Result |
| --- | --- | --- |
| `sheet.parts_from_sketch` | `sketch` (the source sketch), `profiles`, `layers`, `thickness`, `material`, `process`, `bend_radius`, `bend_lines`, `texts`, `keep_layout` (false), `layout_margin` (mm, 10), `same_shapes` (true), `with_source_step` (false) | `components`, `parts`, `parameters`, `layout`, `source`, `warnings`; undo step `Insert Sheet Parts` (with `with_source_step` the source step's) |

### Insert Sheet Parts > Insert Sheet Parts: the parts

```json
{"cmd": "sheet.parts_from_sketch", "sketch": "F1",
 "profiles": [{"region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}", "layer": "PLY10"}],
 "layers": [{"name": "PLY10", "thickness": "10 mm", "material": "plywood_birch"}],
 "texts": [{"text": "Side", "at": [90, 60], "layer": "PLY10"}], "keep_layout": true}
```
