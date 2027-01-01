{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "convert_sheet_parts",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/convert_sheet_parts.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/convert_sheet_parts.json)

Solids that are plates: detect\_sheet\_parts and convert\_sheet\_parts

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/convert_sheet_parts.json)

## Native command JSON Schema

Convert Solids to Sheet Parts: a Convert to Sheet Metal step for each given solid that is a plate, in its own component, with that component's Sheet Rules of the same thickness or new ones that follow the parameter its thickness was made with. A body keeps its id, name and place; a repeated component is converted once. A body that cannot be converted stays as it was and is listed; sheet parts are left alone. One undo step. The query detect\_sheet\_parts lists the solids. Result: converted (body, name, feature, rules), failed (body, name, reason), already, rules. Its reference: model\_reference \{"command": "convert\_sheet\_parts"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The solids to convert, by uid (F3.b0) | minItems: ` 1 ` |
| ` cmd ` | ` "convert_sheet_parts" ` | Yes |  |  |
| ` limits ` | ` object ` | No | What counts as a plate, as the query detect\_sheet\_parts takes it |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` limits `

- ` max_thickness ` — ` number \| string `: The thickest plate; 50 mm when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` min_thickness ` — ` number \| string `: The thinnest plate; 1 mm when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` min_width_ratio ` — ` number `: A plate's least shorter side in thicknesses; 3 when left out

### Upstream examples (not replay-verified)

```json
[
  {
    "bodies": [
      "F3.b0",
      "F4.b0"
    ],
    "cmd": "convert_sheet_parts"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Convert Solids to Sheet Parts: a Convert to Sheet Metal step for each given solid that is a plate, in its own component, with that component's Sheet Rules of the same thickness or new ones that follow the parameter its thickness was made with. A body keeps its id, name and place; a repeated component is converted once. A body that cannot be converted stays as it was and is listed; sheet parts are left alone. One undo step. The query detect_sheet_parts lists the solids. Result: converted (body, name, feature, rules), failed (body, name, reason), already, rules. Its reference: model_reference {\"command\": \"convert_sheet_parts\"}.",
  "examples": [
    {
      "bodies": [
        "F3.b0",
        "F4.b0"
      ],
      "cmd": "convert_sheet_parts"
    }
  ],
  "properties": {
    "bodies": {
      "description": "The solids to convert, by uid (F3.b0)",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "cmd": {
      "const": "convert_sheet_parts"
    },
    "limits": {
      "additionalProperties": false,
      "description": "What counts as a plate, as the query detect_sheet_parts takes it",
      "properties": {
        "max_thickness": {
          "description": "The thickest plate; 50 mm when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "min_thickness": {
          "description": "The thinnest plate; 1 mm when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "min_width_ratio": {
          "description": "A plate's least shorter side in thicknesses; 3 when left out",
          "type": "number"
        }
      },
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "bodies"
  ],
  "title": "convert_sheet_parts",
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

## Solids that are plates: detect_sheet_parts and convert_sheet_parts

The query `detect_sheet_parts` lists every solid of the design and says which
are plates; it changes nothing. The command `convert_sheet_parts` makes sheet
parts of the given ones, one [Convert to Sheet Metal](#sheet-metal) step for
each in its own component, all in one undo step.

```json
{"query": "detect_sheet_parts", "limits": {"min_thickness": 1, "max_thickness": 50, "min_width_ratio": 3}}
{"cmd": "convert_sheet_parts", "bodies": ["F3.b0", "F4.b0"]}
```

A solid is a plate when its largest flat face has flat parallel faces
opposite, all at one distance, that together are as large, when the face's
area times that distance is its volume with the center of mass halfway, when
that distance is within `min_thickness` (1 mm) and `max_thickness` (50 mm),
and when its shorter side is at least `min_width_ratio` (3) thicknesses.
Holes and openings straight through are allowed; a groove, a pocket, a step
or a bevel makes it no plate.

Each row has `body`, `name`, `component`, `component_name`, `quantity` (how
many the design places), `material`, `state` (`plate`, `uncertain`,
`not_plate` with a `reason`, or `sheet_part` for one that is a sheet part
already), `convertible`, `proposed` (a certain plate, not imported),
`imported`, `thickness`, `width` and `height` (the plate's sides) and
`locked`, why a plate cannot be converted here (it is a linked design's).
`to_convert` counts the proposed ones.

A converted body keeps its uid, name and place. It gets its component's Sheet
Rules of the same thickness, or new ones; a thickness made with a parameter
gives rules that follow the parameter. A repeated component is converted
once. The answer lists `converted` (`body`, `name`, `feature`, `rules`),
`failed` (`body`, `name`, `reason`; the others are converted all the same),
`already` (`body`, `name`) and the new `rules`.

Code: `core/model/src/document/sheet_parts.rs`, `core/model-api/src/plates.rs`.
Tests: `core/model-tests/sheet/src/sheet_parts_detected_tests.rs`,
`cli.saw_plan`.
