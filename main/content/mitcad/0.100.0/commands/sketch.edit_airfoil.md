{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.edit_airfoil",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.edit_airfoil.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.edit_airfoil.json)

Airfoils in a sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.edit_airfoil.json)

## Native command JSON Schema

Edit Airfoil: changes the values given, the others stay. Each value keeps its parameter with its name and what uses it, and every curve and point its id, so constraints, dimensions, profiles and features that use them stay. Only a trailing edge that becomes sharp loses its line and the lower surface's own end, with the constraints and dimensions on them. An airfoil file's text in profile replaces the section alone: the trailing edge and the placement keep their parameters. A designation or a profile type of another family changes the family: values both have keep their parameters and formulas, and the others take the family's first ones. Refused as sketch.airfoil refuses, the airfoil unchanged. Result: the editing commands' fields, airfoil and file (as sketch.airfoil's), kept (formulas a designation left: field, formula, value, text, preset, preset\_text), dropped (formulas of values that the new family or a file does not have, also with replace\_formulas: field, formula). Its reference: model\_reference \{"command": "sketch.edit\_airfoil"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` airfoil ` | ` string ` | Yes | The airfoil (k\<n\>, the sketch query's airfoils) |  |
| ` cmd ` | ` "sketch.edit_airfoil" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` chord ` | ` number \| string ` | No | The chord length (100 mm for a new airfoil): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` designation ` | ` string ` | No | A NACA code with its leading zeros, letter and hyphen: 2412, 0012, 23012, 23112 (reflexed), 0012-64, 63-212, 65-415 a=0.5, 63A210; sets the profile's family and values |  |
| ` incidence_angle ` | ` number \| string ` | No | The incidence about the pivot (0); a positive one raises the leading edge: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` pivot_ratio ` | ` number \| string ` | No | The point of the chord that lies at x and y and that the incidence turns about: 0 (the default) the leading edge, 0.25 the quarter chord, 1 the trailing edge: a share of the chord (0.12, "12 %"), a parameter's name or an expression |  |
| ` profile ` | ` object ` | No | The profile's values, shares of the chord: 0.12, "12 %", a parameter's name or an expression. An edit takes only those that change |  |
| ` replace_formulas ` | ` boolean ` | No | The designation's numbers, or with another profile type alone the numbers the formulas give now, in place of formulas; without it they stay and the result's kept names those of another value | default: ` false ` |
| ` trailing_edge ` | ` object ` | No | standard (the default): as the profile's definition gives it, closed by a line; sharp: the surfaces meet in a point; custom: thickness, whatever the chord is |  |
| ` x ` | ` number \| string ` | No | The pivot's x in the sketch (0): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` y ` | ` number \| string ` | No | The pivot's y in the sketch (0): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` profile `

- ` camber_position_ratio ` — ` number \| string `: Four-digit, modified and five-digit: where the greatest camber is from the leading edge, 0.01 to 0.99, five-digit 0.05 to 0.25, reflexed 0.1 to 0.25; of no meaning without camber: a share of the chord (0.12, "12 %"), a parameter's name or an expression
- ` camber_ratio ` — ` number \| string `: Four-digit and modified: the greatest camber, 0 to 0.5; 0 is symmetric: a share of the chord (0.12, "12 %"), a parameter's name or an expression
- ` design_lift_coefficient ` — ` number \| string `: Five-digit, 6-series and 6A-series: the lift coefficient the mean line is designed for, 0 to 2; 0 is symmetric: a number, a parameter's name or an expression
- ` leading_edge_index ` — ` number \| string `: Modified: the leading edge's roundness, 0.1 to 10; 6 is the four-digit profile's, less is sharper: a number, a parameter's name or an expression
- ` name ` — ` string `: file: what to call it instead of the file's first line
- ` reflexed ` — ` boolean `: Five-digit: the mean line turned up at the rear, for no pitching moment; default: ` false `
- ` series ` — ` string `: 6-series (63 to 66) and 6A-series (63A to 65A): the family of thickness forms; enum: ` ["63", "64", "65", "66", "63A", "64A", "65A"] `
- ` text ` — ` string `: file: the text of the airfoil file (.dat, .txt, .csv), x and y on a line, x from 0 to 1, in the Selig or the Lednicer layout; no file is read later
- ` thickness_position_ratio ` — ` number \| string `: Modified: where the profile is thickest, 0.2 to 0.6: a share of the chord (0.12, "12 %"), a parameter's name or an expression
- ` thickness_ratio ` — ` number \| string `: Every family: the greatest thickness, 0.001 to 1, 6-series and 6A-series 0.01 to 0.3: a share of the chord (0.12, "12 %"), a parameter's name or an expression
- ` type ` — ` string `: The family of profiles, each with values of its own, or file: the section of an airfoil file, kept in the design; enum: ` ["naca_four_digit", "naca_five_digit", "naca_four_digit_modified", "naca_six_series", "naca_six_a_series", "file"] `
- ` uniform_load_ratio ` — ` number \| string `: 6-series: how far back the mean line's load is even (a), 0 to 0.99, or 1: a share of the chord (0.12, "12 %"), a parameter's name or an expression

### Structure: ` trailing_edge `

- ` thickness ` — ` number \| string `: custom: the trailing edge's thickness, a length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` type ` — ` string ` (required in this object): How the section ends; enum: ` ["standard", "sharp", "custom"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "airfoil": "k7",
    "cmd": "sketch.edit_airfoil",
    "designation": "NACA 0015",
    "sketch": "F1"
  },
  {
    "airfoil": "k7",
    "chord": 400,
    "cmd": "sketch.edit_airfoil",
    "sketch": "F1",
    "trailing_edge": {
      "thickness": 1,
      "type": "custom"
    }
  },
  {
    "airfoil": "k7",
    "cmd": "sketch.edit_airfoil",
    "profile": {
      "series": "64",
      "type": "naca_six_series"
    },
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edit Airfoil: changes the values given, the others stay. Each value keeps its parameter with its name and what uses it, and every curve and point its id, so constraints, dimensions, profiles and features that use them stay. Only a trailing edge that becomes sharp loses its line and the lower surface's own end, with the constraints and dimensions on them. An airfoil file's text in profile replaces the section alone: the trailing edge and the placement keep their parameters. A designation or a profile type of another family changes the family: values both have keep their parameters and formulas, and the others take the family's first ones. Refused as sketch.airfoil refuses, the airfoil unchanged. Result: the editing commands' fields, airfoil and file (as sketch.airfoil's), kept (formulas a designation left: field, formula, value, text, preset, preset_text), dropped (formulas of values that the new family or a file does not have, also with replace_formulas: field, formula). Its reference: model_reference {\"command\": \"sketch.edit_airfoil\"}.",
  "examples": [
    {
      "airfoil": "k7",
      "cmd": "sketch.edit_airfoil",
      "designation": "NACA 0015",
      "sketch": "F1"
    },
    {
      "airfoil": "k7",
      "chord": 400,
      "cmd": "sketch.edit_airfoil",
      "sketch": "F1",
      "trailing_edge": {
        "thickness": 1,
        "type": "custom"
      }
    },
    {
      "airfoil": "k7",
      "cmd": "sketch.edit_airfoil",
      "profile": {
        "series": "64",
        "type": "naca_six_series"
      },
      "sketch": "F1"
    }
  ],
  "properties": {
    "airfoil": {
      "description": "The airfoil (k<n>, the sketch query's airfoils)",
      "type": "string"
    },
    "chord": {
      "description": "The chord length (100 mm for a new airfoil): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "cmd": {
      "const": "sketch.edit_airfoil"
    },
    "designation": {
      "description": "A NACA code with its leading zeros, letter and hyphen: 2412, 0012, 23012, 23112 (reflexed), 0012-64, 63-212, 65-415 a=0.5, 63A210; sets the profile's family and values",
      "type": "string"
    },
    "incidence_angle": {
      "description": "The incidence about the pivot (0); a positive one raises the leading edge: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "pivot_ratio": {
      "description": "The point of the chord that lies at x and y and that the incidence turns about: 0 (the default) the leading edge, 0.25 the quarter chord, 1 the trailing edge: a share of the chord (0.12, \"12 %\"), a parameter's name or an expression",
      "type": [
        "number",
        "string"
      ]
    },
    "profile": {
      "description": "The profile's values, shares of the chord: 0.12, \"12 %\", a parameter's name or an expression. An edit takes only those that change",
      "properties": {
        "camber_position_ratio": {
          "description": "Four-digit, modified and five-digit: where the greatest camber is from the leading edge, 0.01 to 0.99, five-digit 0.05 to 0.25, reflexed 0.1 to 0.25; of no meaning without camber: a share of the chord (0.12, \"12 %\"), a parameter's name or an expression",
          "type": [
            "number",
            "string"
          ]
        },
        "camber_ratio": {
          "description": "Four-digit and modified: the greatest camber, 0 to 0.5; 0 is symmetric: a share of the chord (0.12, \"12 %\"), a parameter's name or an expression",
          "type": [
            "number",
            "string"
          ]
        },
        "design_lift_coefficient": {
          "description": "Five-digit, 6-series and 6A-series: the lift coefficient the mean line is designed for, 0 to 2; 0 is symmetric: a number, a parameter's name or an expression",
          "type": [
            "number",
            "string"
          ]
        },
        "leading_edge_index": {
          "description": "Modified: the leading edge's roundness, 0.1 to 10; 6 is the four-digit profile's, less is sharper: a number, a parameter's name or an expression",
          "type": [
            "number",
            "string"
          ]
        },
        "name": {
          "description": "file: what to call it instead of the file's first line",
          "type": "string"
        },
        "reflexed": {
          "default": false,
          "description": "Five-digit: the mean line turned up at the rear, for no pitching moment",
          "type": "boolean"
        },
        "series": {
          "description": "6-series (63 to 66) and 6A-series (63A to 65A): the family of thickness forms",
          "enum": [
            "63",
            "64",
            "65",
            "66",
            "63A",
            "64A",
            "65A"
          ],
          "type": "string"
        },
        "text": {
          "description": "file: the text of the airfoil file (.dat, .txt, .csv), x and y on a line, x from 0 to 1, in the Selig or the Lednicer layout; no file is read later",
          "type": "string"
        },
        "thickness_position_ratio": {
          "description": "Modified: where the profile is thickest, 0.2 to 0.6: a share of the chord (0.12, \"12 %\"), a parameter's name or an expression",
          "type": [
            "number",
            "string"
          ]
        },
        "thickness_ratio": {
          "description": "Every family: the greatest thickness, 0.001 to 1, 6-series and 6A-series 0.01 to 0.3: a share of the chord (0.12, \"12 %\"), a parameter's name or an expression",
          "type": [
            "number",
            "string"
          ]
        },
        "type": {
          "description": "The family of profiles, each with values of its own, or file: the section of an airfoil file, kept in the design",
          "enum": [
            "naca_four_digit",
            "naca_five_digit",
            "naca_four_digit_modified",
            "naca_six_series",
            "naca_six_a_series",
            "file"
          ],
          "type": "string"
        },
        "uniform_load_ratio": {
          "description": "6-series: how far back the mean line's load is even (a), 0 to 0.99, or 1: a share of the chord (0.12, \"12 %\"), a parameter's name or an expression",
          "type": [
            "number",
            "string"
          ]
        }
      },
      "type": "object"
    },
    "replace_formulas": {
      "default": false,
      "description": "The designation's numbers, or with another profile type alone the numbers the formulas give now, in place of formulas; without it they stay and the result's kept names those of another value",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "trailing_edge": {
      "description": "standard (the default): as the profile's definition gives it, closed by a line; sharp: the surfaces meet in a point; custom: thickness, whatever the chord is",
      "properties": {
        "thickness": {
          "description": "custom: the trailing edge's thickness, a length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "type": {
          "description": "How the section ends",
          "enum": [
            "standard",
            "sharp",
            "custom"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "x": {
      "description": "The pivot's x in the sketch (0): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "y": {
      "description": "The pivot's y in the sketch (0): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "airfoil"
  ],
  "title": "sketch.edit_airfoil",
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

Airfoils in a sketch

| Command | Fields | Result |
|---|---|---|
| `sketch.edit_airfoil` | `sketch`, `airfoil` (`k<n>`); any of the fields above, `profile` with only the values that change, or with another `type` for [another family](#an-airfoils-profile-values); `replace_formulas` (default false: the designation's numbers, or with another `type` alone the numbers they give now, in place of formulas) | `airfoil` as above; `kept`: the formulas the designation left although they give another value, `dropped`: the formulas of values that the new family, or an airfoil file, does not have, also with `replace_formulas`; both as `airfoil_profile` lists them and left out when there are none |

### Sketch commands > Sketch blocks

- **Cancel Block** (`finish_sketch_block` with `cancel`) also removes what
  was drawn while the block was open, an airfoil too. An
  [airfoil](#airfoils-in-a-sketch) that the sketch had before stays whole
  with the values it has now, also when `sketch.edit_airfoil` changed it
  while the block was open.

## Airfoils in a sketch

```json
{"cmd": "sketch.airfoil", "sketch": "F1", "designation": "NACA 2412", "chord": "Chord = 300 mm",
 "profile": {"thickness_ratio": "Thickness = 12 %"}, "incidence_angle": "3 deg", "pivot_ratio": "25 %"}
{"cmd": "sketch.edit_airfoil", "sketch": "F1", "airfoil": "k1", "chord": 400,
 "trailing_edge": {"type": "sharp"}}
{"cmd": "sketch.edit_airfoil", "sketch": "F1", "airfoil": "k1",
 "profile": {"type": "naca_six_a_series", "series": "64A", "design_lift_coefficient": "Lift = 0.2"}}
```

### Airfoils in a sketch > An airfoil from a file

```json
{"cmd": "sketch.airfoil", "sketch": "F1", "chord": "Chord = 300 mm",
 "profile": {"type": "file", "text": "ROOT SECTION\n1.0000 0.0010\n0.7500 0.0540\n…"}}
{"cmd": "sketch.edit_airfoil", "sketch": "F1", "airfoil": "k1",
 "profile": {"text": "…another file's lines…"}}
{"query": "airfoil_profile", "file": "…the file's lines…"}
```
