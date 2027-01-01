{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.edit_code",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.edit_code.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.edit_code.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.edit_code.json)

## Native command JSON Schema

Changes a QR code. Its reference: model\_reference \{"command": "sketch.edit\_code"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.edit_code" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The code (t\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` angle ` | ` number ` | No | Its angle, radians |  |
| ` at ` | ` array ` of (` number \| string `) | No | Its lower left corner: \[x, y\], sketch coordinates; each a number in mm, or a parameter or expression ("w / 2") the text follows | minItems: ` 2 `; maxItems: ` 2 ` |
| ` ecc ` | ` string ` | No | The error correction level | enum: ` ["L", "M", "Q", "H"] ` |
| ` module ` | ` number \| string ` | No | A module's size; a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` text ` | ` string ` | No | The content |  |


### Structure: ` at `

- ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.edit_code",
    "ecc": "H",
    "id": "t5",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a QR code. Its reference: model_reference {\"command\": \"sketch.edit_code\"}.",
  "examples": [
    {
      "cmd": "sketch.edit_code",
      "ecc": "H",
      "id": "t5",
      "sketch": "F1"
    }
  ],
  "properties": {
    "angle": {
      "description": "Its angle, radians",
      "type": "number"
    },
    "at": {
      "description": "Its lower left corner: [x, y], sketch coordinates; each a number in mm, or a parameter or expression (\"w / 2\") the text follows",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.edit_code"
    },
    "ecc": {
      "description": "The error correction level",
      "enum": [
        "L",
        "M",
        "Q",
        "H"
      ],
      "type": "string"
    },
    "id": {
      "description": "The code (t<n>)",
      "type": "string"
    },
    "module": {
      "description": "A module's size; a parameter or expression is followed, a number replaces one: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "text": {
      "description": "The content",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "id"
  ],
  "title": "sketch.edit_code",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.edit_code` | `id` (`t5`), and any of `text`, `at`, `module` (`at` and `module` as in `sketch.add_code`; a number replaces a parameter), `angle`, `ecc` | undo step `Edit QR Code in Sketch1`; refused as `sketch.add_code` |

### Sketch commands > Sketch texts and QR codes

A sketch text (`sketch.add_text`, `sketch.edit_text`) and a QR code (a
text with `code`, `sketch.add_code`, `sketch.edit_code`) are kept in the
sketch's `texts` (see the sketch definition) and laid out at every solve;
their glyph contours bound profiles, but they are no sketch geometry:
Trim, Offset and the other sketch tools do not take them until
`sketch.explode_text` turns them into curves ([Explode
Text](#explode-text)). A text's place moves with `sketch.move`'s `texts`
([Moving and copying texts](#moving-and-copying-texts)).

#### Sketch commands > Sketch texts and QR codes > Text numbers as parameters

A sketch text's height, the x and y of its anchor (`at`), its angle and
its character spacing take a parameter's name or an expression of
parameters, and the text follows it: `sketch.add_text`'s `height`,
`angle`, `spacing` and each of `at`'s two coordinates, and the same in
`sketch.edit_text`, are a number (mm, radians, percent) or a text
(`"height": "TextH"`, `"at": [0, "Width / 2 + 3 mm"]`, `"angle": "30 deg"`).
`sketch.add_code` and `sketch.edit_code` take `module` (the module size,
the code's `height`) and `at` (the corner of its modules) so too ([QR
codes](#qr-codes)). So do `line_spacing` (mm), `width_scale`
(a plain number, percent) and `frame_margin` (mm) do too (slots
`texts[t9].line_spacing`, `texts[t9].width_scale`,
`texts[t9].frame_margin`); a negative line spacing or frame margin and a
width scale of 0 % or less are refused in words.

#### Sketch commands > Sketch texts and QR codes > QR codes

`sketch.add_code` takes its `module` (the module size) and each of `at`'s
two coordinates (the lower left corner of its modules) as a number (mm) or
as a parameter's name or an expression of parameters, as
`sketch.edit_code` does ([Text numbers as
parameters](#text-numbers-as-parameters)):

```json
{"cmd": "sketch.add_code", "sketch": "F1", "text": "MC",
 "module": "QrM", "at": ["QrX", "QrX + 3 mm"]}
```

- A parameter's name makes the code follow that parameter; an expression
  becomes the sketch's own parameter of the number (slot
  `texts[t9].height` for the module size, `texts[t9].x`, `texts[t9].y`),
  kept in the sketch's `text_numbers`. A changed parameter changes the
  code's size and place at the next evaluation; the `sketch` query's
  `numbers` tell them, so Edit QR Code shows the formula again.

- The code is checked with the values the expressions give at the
  command: a content the code cannot hold or a module size not greater
  than zero is refused in words.

- A plain number, as a number or typed as text (`0.5`, `"0.5 mm"`), is the
  code's own; `module` left out is 1 mm and `at` left out [0, 0]. `angle`
  is a plain number (radians).
