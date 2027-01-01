{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.add_code",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.add_code.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.add_code.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.add_code.json)

## Native command JSON Schema

A QR code of a text. Its reference: model\_reference \{"command": "sketch.add\_code"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.add_code" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` text ` | ` string ` | Yes | The content |  |
| ` angle ` | ` number ` | No | Its angle, radians |  |
| ` at ` | ` array ` of (` number \| string `) | No | Its lower left corner; default \[0, 0\]: \[x, y\], sketch coordinates; each a number in mm, or a parameter or expression ("w / 2") the text follows | minItems: ` 2 `; maxItems: ` 2 ` |
| ` ecc ` | ` string ` | No | The error correction level | default: ` "M" `; enum: ` ["L", "M", "Q", "H"] ` |
| ` kind ` | ` string ` | No | The code | enum: ` ["qr"] ` |
| ` module ` | ` number \| string ` | No | A module's size, default 1 mm; a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` at `

- ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.add_code",
    "module": 0.8,
    "sketch": "F1",
    "text": "https://example.org"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A QR code of a text. Its reference: model_reference {\"command\": \"sketch.add_code\"}.",
  "examples": [
    {
      "cmd": "sketch.add_code",
      "module": 0.8,
      "sketch": "F1",
      "text": "https://example.org"
    }
  ],
  "properties": {
    "angle": {
      "description": "Its angle, radians",
      "type": "number"
    },
    "at": {
      "description": "Its lower left corner; default [0, 0]: [x, y], sketch coordinates; each a number in mm, or a parameter or expression (\"w / 2\") the text follows",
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
      "const": "sketch.add_code"
    },
    "ecc": {
      "default": "M",
      "description": "The error correction level",
      "enum": [
        "L",
        "M",
        "Q",
        "H"
      ],
      "type": "string"
    },
    "kind": {
      "description": "The code",
      "enum": [
        "qr"
      ],
      "type": "string"
    },
    "module": {
      "description": "A module's size, default 1 mm; a parameter or expression is followed: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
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
    "text"
  ],
  "title": "sketch.add_code",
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
| `sketch.add_code` | `text` (the content), `at` (the lower left corner of its modules, default [0, 0]), `module` (the module size, mm, default 1) — `module` and each coordinate of `at` a number or a parameter's name or an expression the code follows — `angle` (radians, a number), `kind` (`qr`), `ecc` (`L`, `M` default, `Q`, `H`) | a text with `code` (see the sketch definition's `texts`), `texts` [its id]; undo step `Add QR Code to Sketch1`; a content no QR code holds (too long for the level) or a module size not greater than zero (with the values the expressions give) is refused in words; see [QR codes](#qr-codes) |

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
