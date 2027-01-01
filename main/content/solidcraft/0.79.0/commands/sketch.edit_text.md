{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.edit_text",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.edit_text.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.edit_text.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.edit_text.json)

## Input JSON Schema

Change texts: one by \`link\` (or \`entity\`, one of its curves) with the keys to change, or several at once by \`edits\`, the design rebuilt once, all or nothing. What is left out stays; a number replaces an expression, and so does moving the text. With \`edits\`, the other keys of the call (but \`live\`) are not read.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` align ` | ` string ` | No | The lines against \`at\`, or along the path: left, center (or centre) or right, either case. Default: left. When editing, kept when left out. | pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Ll][Ee][Ff][Tt]\|[Cc][Ee][Nn][Tt][Ee][Rr]\|[Cc][Ee][Nn][Tt][Rr][Ee]\|[Rr][Ii][Gg][Hh][Tt])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" ` |
| ` angle ` | ` number ` \| ` string ` | No | The direction of the baseline, counter-clockwise from sketch X: a number of degrees or an expression. Default: 0. When editing, kept when left out. Does not turn a text on a \`path\`. |  |
| ` at ` | ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| [` Point2 `](#input-json-schema-type-point2) | No | The baseline start, \[x, y\] in mm, or \{x, y\}; in \`\[x, y\]\` each is a number or an expression over the design's parameters as a string (\`"plate\_width / 2"\`), which the text keeps and follows. Needed to make a text; when editing, kept when left out (and moving a text replaces its expressions with numbers). Does not place a text on a \`path\`. |  |
| ` bold ` | ` boolean ` | No | An installed family's bold face (without one, the letters are drawn heavier). Default: false. When editing, kept when left out. |  |
| ` color ` | ` array ` of (` integer `) \| ` null ` | No | The text's RGB colour (0–255); \`null\` restores the theme colour. When editing, kept when left out. |  |
| ` edits ` | ` array ` of ([` TextEdit `](#input-json-schema-type-textedit)) | No | Several texts changed together: each is \`link\` or \`entity\` with the keys to change. | minItems: ` 1 `; maxItems: ` 1000 ` |
| ` entity ` | ` string ` | No | One of the text's curves, by id, when there is no \`link\`. |  |
| ` font ` | ` string ` | No | An installed font's family or full name, or a .ttf or .otf file path (\`~\` and \`%VAR%\` expand). Use \`=LabelFont\` to follow a text parameter naming an installed family. Empty selects the built-in Liberation Sans (the default). Omit to keep the current choice when editing. Choosing a literal font removes the parameter reference. |  |
| ` height ` | ` number ` \| ` string ` | No | The capital height in mm (above 0, below 100 000), a number or an expression over the design's parameters. Default: 5. When editing, kept when left out. |  |
| ` italic ` | ` boolean ` | No | An installed family's italic face (without one, the text is slanted). Default: false. When editing, kept when left out. |  |
| ` letter_spacing ` | ` number ` \| ` string ` | No | Extra space between letters: a number of mm or an expression. Default: 0. When editing, kept when left out. |  |
| ` line_spacing ` | ` number ` \| ` string ` | No | The line distance as a multiple of the font's (above 0), or an expression. Default: 1. When editing, kept when left out. |  |
| ` link ` | ` string ` | No | The text's link id (the \`link\` the text's reply names). |  |
| ` live ` | ` boolean ` | No | One frame of an interactive change: the sketch is solved and shown, the features after it stay as they were until \`sketch.drag\_end\`. A call with \`live: true\` is not checked against this schema yet. |  |
| ` path ` | ` string ` | No | A curve id of the sketch the baseline follows; empty: none. \`at\` and \`angle\` then do not place the text, and the curve becomes construction, a guide the letters stand on. When editing, kept when left out. |  |
| ` reverse ` | ` boolean ` | No | Run the text the other way along its \`path\`. Default: false. When editing, kept when left out. |  |
| ` sketch ` | ` integer \| string ` | No | Only for the reply's \`created\`, which compares this sketch (default: the one being edited); the text always goes into the sketch being edited. |  |
| ` text ` | ` string ` | No | The words, at most 1000 characters, \`\\n\` breaking lines; not blank. Not with \`text\_expression\`. When editing, kept when left out. | maxLength: ` 1000 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` text_expression ` | ` string ` | No | The words built from text parameters (\`parameters.add\` with unit text), number parameters and quoted texts joined by \`+\` (\`"Label + '-L'"\`, \`"'W' + Width"\`; \`number(Width, 2)\` is a number with 2 decimals). The text keeps it and follows the parameters; the reply's \`exprs\` returns it as \`text\`. Not with \`text\`. When editing, typed words replace it. |  |
| ` vertical_align ` | ` string ` | No | The block of lines against \`at\`, or the path: baseline (the first line's), top, middle (or center, centre) or bottom, either case. Default: baseline. When editing, kept when left out. | pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Bb][Aa][Ss][Ee][Ll][Ii][Nn][Ee]\|[Tt][Oo][Pp]\|[Mm][Ii][Dd][Dd][Ll][Ee]\|[Cc][Ee][Nn][Tt][Ee][Rr]\|[Cc][Ee][Nn][Tt][Rr][Ee]\|[Bb][Oo][Tt][Tt][Oo][Mm])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" ` |


### Structure: ` angle `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Structure: ` at `

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — [` Point2 `](#input-json-schema-type-point2)

### Structure: ` color `

- ` anyOf 1 ` — ` array ` of (` integer `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" `
- ` anyOf 2 ` — ` null `

### Structure: ` edits `

- ` Array item ` — [` TextEdit `](#input-json-schema-type-textedit)

### Structure: ` height `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` 1e-06 `; exclusiveMaximum: ` 100000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Structure: ` letter_spacing `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Structure: ` line_spacing `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` 0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Referenced types

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type TextEdit

` not specified ` \| ` not specified `

One text's change: the text by \`link\` or \`entity\`, and the keys to change; the rest is kept.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` align ` | ` string ` | No | The lines against \`at\`, or along the path: left, center (or centre) or right, either case. Default: left. When editing, kept when left out. | pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Ll][Ee][Ff][Tt]\|[Cc][Ee][Nn][Tt][Ee][Rr]\|[Cc][Ee][Nn][Tt][Rr][Ee]\|[Rr][Ii][Gg][Hh][Tt])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" ` |
| ` angle ` | ` number ` \| ` string ` | No | The direction of the baseline, counter-clockwise from sketch X: a number of degrees or an expression. Default: 0. When editing, kept when left out. Does not turn a text on a \`path\`. |  |
| ` at ` | ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| [` Point2 `](#input-json-schema-type-point2) | No | The baseline start, \[x, y\] in mm, or \{x, y\}; in \`\[x, y\]\` each is a number or an expression over the design's parameters as a string (\`"plate\_width / 2"\`), which the text keeps and follows. Needed to make a text; when editing, kept when left out (and moving a text replaces its expressions with numbers). Does not place a text on a \`path\`. |  |
| ` bold ` | ` boolean ` | No | An installed family's bold face (without one, the letters are drawn heavier). Default: false. When editing, kept when left out. |  |
| ` color ` | ` array ` of (` integer `) \| ` null ` | No | The text's RGB colour (0–255); \`null\` restores the theme colour. When editing, kept when left out. |  |
| ` entity ` | ` string ` | No | One of the text's curves, by id, when there is no \`link\`. |  |
| ` font ` | ` string ` | No | An installed font's family or full name, or a .ttf or .otf file path (\`~\` and \`%VAR%\` expand). Use \`=LabelFont\` to follow a text parameter naming an installed family. Empty selects the built-in Liberation Sans (the default). Omit to keep the current choice when editing. Choosing a literal font removes the parameter reference. |  |
| ` height ` | ` number ` \| ` string ` | No | The capital height in mm (above 0, below 100 000), a number or an expression over the design's parameters. Default: 5. When editing, kept when left out. |  |
| ` italic ` | ` boolean ` | No | An installed family's italic face (without one, the text is slanted). Default: false. When editing, kept when left out. |  |
| ` letter_spacing ` | ` number ` \| ` string ` | No | Extra space between letters: a number of mm or an expression. Default: 0. When editing, kept when left out. |  |
| ` line_spacing ` | ` number ` \| ` string ` | No | The line distance as a multiple of the font's (above 0), or an expression. Default: 1. When editing, kept when left out. |  |
| ` link ` | ` string ` | No | The text's link id (the \`link\` the text's reply names). |  |
| ` path ` | ` string ` | No | A curve id of the sketch the baseline follows; empty: none. \`at\` and \`angle\` then do not place the text, and the curve becomes construction, a guide the letters stand on. When editing, kept when left out. |  |
| ` reverse ` | ` boolean ` | No | Run the text the other way along its \`path\`. Default: false. When editing, kept when left out. |  |
| ` text ` | ` string ` | No | The words, at most 1000 characters, \`\\n\` breaking lines; not blank. Not with \`text\_expression\`. When editing, kept when left out. | maxLength: ` 1000 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` text_expression ` | ` string ` | No | The words built from text parameters (\`parameters.add\` with unit text), number parameters and quoted texts joined by \`+\` (\`"Label + '-L'"\`, \`"'W' + Width"\`; \`number(Width, 2)\` is a number with 2 decimals). The text keeps it and follows the parameters; the reply's \`exprs\` returns it as \`text\`. Not with \`text\`. When editing, typed words replace it. |  |
| ` vertical_align ` | ` string ` | No | The block of lines against \`at\`, or the path: baseline (the first line's), top, middle (or center, centre) or bottom, either case. Default: baseline. When editing, kept when left out. | pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Bb][Aa][Ss][Ee][Ll][Ii][Nn][Ee]\|[Tt][Oo][Pp]\|[Mm][Ii][Dd][Dd][Ll][Ee]\|[Cc][Ee][Nn][Tt][Ee][Rr]\|[Cc][Ee][Nn][Tt][Rr][Ee]\|[Bb][Oo][Tt][Tt][Oo][Mm])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
    "TextEdit": {
      "additionalProperties": false,
      "anyOf": [
        {
          "required": [
            "link"
          ]
        },
        {
          "required": [
            "entity"
          ]
        }
      ],
      "description": "One text's change: the text by `link` or `entity`, and the keys to change; the rest is kept.",
      "properties": {
        "align": {
          "description": "The lines against `at`, or along the path: left, center (or centre) or right, either case.\nDefault: left. When editing, kept when left out.",
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Ll][Ee][Ff][Tt]|[Cc][Ee][Nn][Tt][Ee][Rr]|[Cc][Ee][Nn][Tt][Rr][Ee]|[Rr][Ii][Gg][Hh][Tt])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        "angle": {
          "anyOf": [
            {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            {
              "maxLength": 4096,
              "minLength": 1,
              "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
              "type": "string"
            }
          ],
          "description": "The direction of the baseline, counter-clockwise from sketch X: a number of degrees or an\nexpression. Default: 0. When editing, kept when left out. Does not turn a text on a `path`."
        },
        "at": {
          "anyOf": [
            {
              "items": {
                "$ref": "#/$defs/LengthExpr"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            {
              "$ref": "#/$defs/Point2"
            }
          ],
          "description": "The baseline start, [x, y] in mm, or {x, y}; in `[x, y]` each is a number or an expression\nover the design's parameters as a string (`\"plate_width / 2\"`), which the text keeps and\nfollows. Needed to make a text; when editing, kept when left out (and moving a text\nreplaces its expressions with numbers). Does not place a text on a `path`."
        },
        "bold": {
          "description": "An installed family's bold face (without one, the letters are drawn heavier). Default: false. When editing, kept when left out.",
          "type": "boolean"
        },
        "color": {
          "anyOf": [
            {
              "items": {
                "format": "uint8",
                "maximum": 255,
                "minimum": 0,
                "type": "integer"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            {
              "type": "null"
            }
          ],
          "description": "The text's RGB colour (0–255); `null` restores the theme colour.\nWhen editing, kept when left out."
        },
        "entity": {
          "description": "One of the text's curves, by id, when there is no `link`.",
          "type": "string"
        },
        "font": {
          "description": "An installed font's family or full name, or a .ttf or .otf file path (`~` and `%VAR%`\nexpand). Use `=LabelFont` to follow a text parameter naming an installed family.\nEmpty selects the built-in Liberation Sans (the default). Omit to keep the current\nchoice when editing. Choosing a literal font removes the parameter reference.",
          "type": "string"
        },
        "height": {
          "anyOf": [
            {
              "exclusiveMaximum": 100000.0,
              "exclusiveMinimum": 1e-06,
              "type": "number"
            },
            {
              "maxLength": 4096,
              "minLength": 1,
              "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
              "type": "string"
            }
          ],
          "description": "The capital height in mm (above 0, below 100 000), a number or an expression over the\ndesign's parameters. Default: 5. When editing, kept when left out."
        },
        "italic": {
          "description": "An installed family's italic face (without one, the text is slanted). Default: false. When\nediting, kept when left out.",
          "type": "boolean"
        },
        "letter_spacing": {
          "anyOf": [
            {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            {
              "maxLength": 4096,
              "minLength": 1,
              "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
              "type": "string"
            }
          ],
          "description": "Extra space between letters: a number of mm or an expression. Default: 0. When editing,\nkept when left out."
        },
        "line_spacing": {
          "anyOf": [
            {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": 0,
              "type": "number"
            },
            {
              "maxLength": 4096,
              "minLength": 1,
              "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
              "type": "string"
            }
          ],
          "description": "The line distance as a multiple of the font's (above 0), or an expression. Default: 1.\nWhen editing, kept when left out."
        },
        "link": {
          "description": "The text's link id (the `link` the text's reply names).",
          "type": "string"
        },
        "path": {
          "description": "A curve id of the sketch the baseline follows; empty: none. `at` and `angle` then do not\nplace the text, and the curve becomes construction, a guide the letters stand on. When\nediting, kept when left out.",
          "type": "string"
        },
        "reverse": {
          "description": "Run the text the other way along its `path`. Default: false. When editing, kept when left\nout.",
          "type": "boolean"
        },
        "text": {
          "description": "The words, at most 1000 characters, `\\n` breaking lines; not blank. Not with\n`text_expression`. When editing, kept when left out.",
          "maxLength": 1000,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        },
        "text_expression": {
          "description": "The words built from text parameters (`parameters.add` with unit text), number parameters\nand quoted texts joined by `+` (`\"Label + '-L'\"`, `\"'W' + Width\"`; `number(Width, 2)` is\na number with 2 decimals). The text keeps it and follows the parameters; the reply's\n`exprs` returns it as `text`. Not with `text`. When editing, typed words replace it.",
          "type": "string"
        },
        "vertical_align": {
          "description": "The block of lines against `at`, or the path: baseline (the first line's), top, middle (or\ncenter, centre) or bottom, either case. Default: baseline. When editing, kept when left out.",
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Bb][Aa][Ss][Ee][Ll][Ii][Nn][Ee]|[Tt][Oo][Pp]|[Mm][Ii][Dd][Dd][Ll][Ee]|[Cc][Ee][Nn][Tt][Ee][Rr]|[Cc][Ee][Nn][Tt][Rr][Ee]|[Bb][Oo][Tt][Tt][Oo][Mm])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        }
      },
      "title": "TextEdit",
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "link"
      ]
    },
    {
      "required": [
        "entity"
      ]
    },
    {
      "required": [
        "edits"
      ]
    }
  ],
  "description": "Change texts: one by `link` (or `entity`, one of its curves) with the keys to change, or several at once by `edits`, the design rebuilt once, all or nothing. What is left out stays; a number replaces an expression, and so does moving the text. With `edits`, the other keys of the call (but `live`) are not read.",
  "properties": {
    "align": {
      "description": "The lines against `at`, or along the path: left, center (or centre) or right, either case.\nDefault: left. When editing, kept when left out.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Ll][Ee][Ff][Tt]|[Cc][Ee][Nn][Tt][Ee][Rr]|[Cc][Ee][Nn][Tt][Rr][Ee]|[Rr][Ii][Gg][Hh][Tt])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "angle": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "The direction of the baseline, counter-clockwise from sketch X: a number of degrees or an\nexpression. Default: 0. When editing, kept when left out. Does not turn a text on a `path`."
    },
    "at": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "$ref": "#/$defs/Point2"
        }
      ],
      "description": "The baseline start, [x, y] in mm, or {x, y}; in `[x, y]` each is a number or an expression\nover the design's parameters as a string (`\"plate_width / 2\"`), which the text keeps and\nfollows. Needed to make a text; when editing, kept when left out (and moving a text\nreplaces its expressions with numbers). Does not place a text on a `path`."
    },
    "bold": {
      "description": "An installed family's bold face (without one, the letters are drawn heavier). Default: false. When editing, kept when left out.",
      "type": "boolean"
    },
    "color": {
      "anyOf": [
        {
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "description": "The text's RGB colour (0–255); `null` restores the theme colour.\nWhen editing, kept when left out."
    },
    "edits": {
      "description": "Several texts changed together: each is `link` or `entity` with the keys to change.",
      "items": {
        "$ref": "#/$defs/TextEdit"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    },
    "entity": {
      "description": "One of the text's curves, by id, when there is no `link`.",
      "type": "string"
    },
    "font": {
      "description": "An installed font's family or full name, or a .ttf or .otf file path (`~` and `%VAR%`\nexpand). Use `=LabelFont` to follow a text parameter naming an installed family.\nEmpty selects the built-in Liberation Sans (the default). Omit to keep the current\nchoice when editing. Choosing a literal font removes the parameter reference.",
      "type": "string"
    },
    "height": {
      "anyOf": [
        {
          "exclusiveMaximum": 100000.0,
          "exclusiveMinimum": 1e-06,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "The capital height in mm (above 0, below 100 000), a number or an expression over the\ndesign's parameters. Default: 5. When editing, kept when left out."
    },
    "italic": {
      "description": "An installed family's italic face (without one, the text is slanted). Default: false. When\nediting, kept when left out.",
      "type": "boolean"
    },
    "letter_spacing": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "Extra space between letters: a number of mm or an expression. Default: 0. When editing,\nkept when left out."
    },
    "line_spacing": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": 0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "The line distance as a multiple of the font's (above 0), or an expression. Default: 1.\nWhen editing, kept when left out."
    },
    "link": {
      "description": "The text's link id (the `link` the text's reply names).",
      "type": "string"
    },
    "live": {
      "description": "One frame of an interactive change: the sketch is solved and shown, the features after it stay as they were until `sketch.drag_end`. A call with `live: true` is not checked against this schema yet.",
      "type": "boolean"
    },
    "path": {
      "description": "A curve id of the sketch the baseline follows; empty: none. `at` and `angle` then do not\nplace the text, and the curve becomes construction, a guide the letters stand on. When\nediting, kept when left out.",
      "type": "string"
    },
    "reverse": {
      "description": "Run the text the other way along its `path`. Default: false. When editing, kept when left\nout.",
      "type": "boolean"
    },
    "sketch": {
      "description": "Only for the reply's `created`, which compares this sketch (default: the one being edited); the text always goes into the sketch being edited.",
      "type": [
        "integer",
        "string"
      ]
    },
    "text": {
      "description": "The words, at most 1000 characters, `\\n` breaking lines; not blank. Not with\n`text_expression`. When editing, kept when left out.",
      "maxLength": 1000,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "text_expression": {
      "description": "The words built from text parameters (`parameters.add` with unit text), number parameters\nand quoted texts joined by `+` (`\"Label + '-L'\"`, `\"'W' + Width\"`; `number(Width, 2)` is\na number with 2 decimals). The text keeps it and follows the parameters; the reply's\n`exprs` returns it as `text`. Not with `text`. When editing, typed words replace it.",
      "type": "string"
    },
    "vertical_align": {
      "description": "The block of lines against `at`, or the path: baseline (the first line's), top, middle (or\ncenter, centre) or bottom, either case. Default: baseline. When editing, kept when left out.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Bb][Aa][Ss][Ee][Ll][Ii][Nn][Ee]|[Tt][Oo][Pp]|[Mm][Ii][Dd][Dd][Ll][Ee]|[Cc][Ee][Nn][Tt][Ee][Rr]|[Cc][Ee][Nn][Tt][Rr][Ee]|[Bb][Oo][Tt][Tt][Oo][Mm])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    }
  },
  "title": "EditTextParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.edit\_text\` returns: one text's result, or each edit's.

- ` anyOf 1 ` — [` TextResult `](#output-json-schema-type-textresult)
- ` anyOf 2 ` — [` TextEditsResult `](#output-json-schema-type-texteditsresult)

### Referenced types

#### Output JSON Schema type TextChange

` object `

One text made or changed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of its curves. |  |
| ` guide ` | ` string \| null ` | Yes | The curve the text follows that became construction, a guide the letters stand on; null when none did. |  |
| ` link ` | ` string ` | Yes | The text's link id. |  |
| ` exprs ` | [` TextExpressions `](#output-json-schema-type-textexpressions) \| ` null ` | No | The expressions the text keeps; absent when it keeps none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TextEditsResult

` object `

What \`sketch.edit\_text\` returns for \`edits\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edits ` | ` array ` of ([` TextChange `](#output-json-schema-type-textchange)) | Yes | Each edit's result, in order. |  |
| ` created ` | ` not specified ` | No | What it added: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | Warnings about the edited texts, such as characters a chosen font lacks. |  |


#### Output JSON Schema type TextExpressions

` object `

The expressions behind a text's numbers, words and font family.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` string \| null ` | No | The angle. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` font ` | ` string \| null ` | No | The name of the text parameter supplying the font family, without the leading \`=\`. |  |
| ` height ` | ` string \| null ` | No | The height. |  |
| ` letter_spacing ` | ` string \| null ` | No | The letter spacing. |  |
| ` line_spacing ` | ` string \| null ` | No | The line spacing. |  |
| ` text ` | ` string \| null ` | No | The words (\`text\_expression\`). |  |
| ` x ` | ` string \| null ` | No | \`at\`'s x. |  |
| ` y ` | ` string \| null ` | No | \`at\`'s y. |  |


#### Output JSON Schema type TextResult

` object `

What \`sketch.text\` returns, and \`sketch.edit\_text\` for one text.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of its curves. |  |
| ` guide ` | ` string \| null ` | Yes | The curve the text follows that became construction, a guide the letters stand on; null when none did. |  |
| ` link ` | ` string ` | Yes | The text's link id. |  |
| ` created ` | ` not specified ` | No | What it added: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` exprs ` | [` TextExpressions `](#output-json-schema-type-textexpressions) \| ` null ` | No | The expressions the text keeps; absent when it keeps none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | Warnings about the text, such as characters the chosen font lacks. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "TextChange": {
      "description": "One text made or changed.",
      "properties": {
        "curves": {
          "description": "The ids of its curves.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "exprs": {
          "anyOf": [
            {
              "$ref": "#/$defs/TextExpressions"
            },
            {
              "type": "null"
            }
          ],
          "description": "The expressions the text keeps; absent when it keeps none."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "guide": {
          "description": "The curve the text follows that became construction, a guide the letters stand on; null\nwhen none did.",
          "type": [
            "string",
            "null"
          ]
        },
        "link": {
          "description": "The text's link id.",
          "type": "string"
        }
      },
      "required": [
        "link",
        "curves",
        "guide"
      ],
      "type": "object"
    },
    "TextEditsResult": {
      "description": "What `sketch.edit_text` returns for `edits`.",
      "properties": {
        "created": {
          "description": "What it added: `{points, curves, constraints, dimensions}`."
        },
        "edits": {
          "description": "Each edit's result, in order.",
          "items": {
            "$ref": "#/$defs/TextChange"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "warnings": {
          "description": "Warnings about the edited texts, such as characters a chosen font lacks.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "edits"
      ],
      "type": "object"
    },
    "TextExpressions": {
      "description": "The expressions behind a text's numbers, words and font family.",
      "properties": {
        "angle": {
          "description": "The angle.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "font": {
          "description": "The name of the text parameter supplying the font family, without the leading `=`.",
          "type": [
            "string",
            "null"
          ]
        },
        "height": {
          "description": "The height.",
          "type": [
            "string",
            "null"
          ]
        },
        "letter_spacing": {
          "description": "The letter spacing.",
          "type": [
            "string",
            "null"
          ]
        },
        "line_spacing": {
          "description": "The line spacing.",
          "type": [
            "string",
            "null"
          ]
        },
        "text": {
          "description": "The words (`text_expression`).",
          "type": [
            "string",
            "null"
          ]
        },
        "x": {
          "description": "`at`'s x.",
          "type": [
            "string",
            "null"
          ]
        },
        "y": {
          "description": "`at`'s y.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "TextResult": {
      "description": "What `sketch.text` returns, and `sketch.edit_text` for one text.",
      "properties": {
        "created": {
          "description": "What it added: `{points, curves, constraints, dimensions}`."
        },
        "curves": {
          "description": "The ids of its curves.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "exprs": {
          "anyOf": [
            {
              "$ref": "#/$defs/TextExpressions"
            },
            {
              "type": "null"
            }
          ],
          "description": "The expressions the text keeps; absent when it keeps none."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "guide": {
          "description": "The curve the text follows that became construction, a guide the letters stand on; null\nwhen none did.",
          "type": [
            "string",
            "null"
          ]
        },
        "link": {
          "description": "The text's link id.",
          "type": "string"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "warnings": {
          "description": "Warnings about the text, such as characters the chosen font lacks.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "link",
        "curves",
        "guide"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/TextResult"
    },
    {
      "$ref": "#/$defs/TextEditsResult"
    }
  ],
  "description": "What `sketch.edit_text` returns: one text's result, or each edit's.",
  "title": "EditTextResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
link: the text's link id (or entity: one of its curves), text? or text_expression? (as in sketch.text; typed words replace the expression), at?, height?, angle?: deg (numbers or expressions as in sketch.text; a number replaces an expression, and so does moving the text), font?: =LabelFont as in sketch.text, family or file path (a literal replaces the parameter, empty: the built-in font; returns `warnings` when characters lack glyphs in the font), bold?, italic?: bool (an installed family's bold or italic face; without one, bold is drawn heavier and italic slanted), align?: left|center|right (the lines against `at`, or along the path), vertical_align?: baseline|top|middle|bottom (the block of lines against `at` or the path: the first line's baseline (default), its capitals' tops, halfway between those and the last line's baseline, or the bottom of the last line's descenders), letter_spacing?: extra mm between letters, or an expression, line_spacing?: times the font's line distance (default 1), or an expression, path?: a curve id of the sketch the baseline follows ("": none; `at` and `angle` then do not place the text; the curve becomes construction, a guide the letters stand on), reverse?: bool (the other way along the path) (each kept when left out); or edits: [{link or entity, text?, at?, …}]: several texts changed together, the design rebuilt once (all or nothing; returns edits: each one's result); live?: bool: one frame of an interactive change (the sketch is solved, the features after it stay as they were until `sketch.drag_end`); sketch?: id or name (default: the sketch being edited): it only picks the sketch that the reply's `created` compares. The text always goes into the sketch being edited, so a sketch must be open. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "edit",
  "id": "sketch.edit_text",
  "label": "Edit Text",
  "panel": "",
  "params": "link: the text's link id (or entity: one of its curves), text? or text_expression? (as in sketch.text; typed words replace the expression), at?, height?, angle?: deg (numbers or expressions as in sketch.text; a number replaces an expression, and so does moving the text), font?: =LabelFont as in sketch.text, family or file path (a literal replaces the parameter, empty: the built-in font; returns `warnings` when characters lack glyphs in the font), bold?, italic?: bool (an installed family's bold or italic face; without one, bold is drawn heavier and italic slanted), align?: left|center|right (the lines against `at`, or along the path), vertical_align?: baseline|top|middle|bottom (the block of lines against `at` or the path: the first line's baseline (default), its capitals' tops, halfway between those and the last line's baseline, or the bottom of the last line's descenders), letter_spacing?: extra mm between letters, or an expression, line_spacing?: times the font's line distance (default 1), or an expression, path?: a curve id of the sketch the baseline follows (\"\": none; `at` and `angle` then do not place the text; the curve becomes construction, a guide the letters stand on), reverse?: bool (the other way along the path) (each kept when left out); or edits: [{link or entity, text?, at?, …}]: several texts changed together, the design rebuilt once (all or nothing; returns edits: each one's result); live?: bool: one frame of an interactive change (the sketch is solved, the features after it stay as they were until `sketch.drag_end`); sketch?: id or name (default: the sketch being edited): it only picks the sketch that the reply's `created` compares. The text always goes into the sketch being edited, so a sketch must be open. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
