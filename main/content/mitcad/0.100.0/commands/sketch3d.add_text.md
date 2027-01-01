{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.add_text",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.add_text.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.add_text.json)

3D sketch commands \> Drawing in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.add_text.json)

## Native command JSON Schema

A plane-bound text. Its reference: model\_reference \{"command": "sketch3d.add\_text"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Its anchor (a text has no point there): \[x, y, z\] in the sketch's frame (numbers only) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` cmd ` | ` "sketch3d.add_text" ` | Yes |  |  |
| ` height ` | ` number ` | Yes | Its height, mm |  |
| ` plane ` | ` string ` \| ` object ` | Yes | The plane the shape lies on, through its first point given: a frame plane (xy, yz or zx), or a rotated plane \{"x": \[x, y, z\], "normal": \[x, y, z\]\} |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` text ` | ` string ` | Yes | The text |  |
| ` align ` | ` string ` | No | Horizontal alignment | enum: ` ["left", "center", "right"] ` |
| ` angle ` | ` number ` | No | Its angle, radians |  |
| ` bold ` | ` boolean ` | No | Bold | default: ` false ` |
| ` font ` | ` string ` | No | An installed font's family |  |
| ` frame ` | ` array ` of (` number `) | No | The frame's opposite corner: a text in a frame: \[x, y, z\] in the sketch's frame (numbers only) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` italic ` | ` boolean ` | No | Italic | default: ` false ` |
| ` valign ` | ` string ` | No | Vertical alignment | enum: ` ["baseline", "bottom", "middle", "top"] ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` frame `

- ` Array item ` — ` number `

### Structure: ` plane `

- ` oneOf 1 ` — ` string `: enum: ` ["xy", "yz", "zx"] `
- ` oneOf 2 ` — ` object `
    - ` normal ` — ` array<not specified> ` (required in this object)
    - ` x ` — ` array<not specified> ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      0,
      0,
      0
    ],
    "cmd": "sketch3d.add_text",
    "height": 5,
    "plane": "xy",
    "sketch": "F1",
    "text": "A"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A plane-bound text. Its reference: model_reference {\"command\": \"sketch3d.add_text\"}.",
  "examples": [
    {
      "at": [
        0,
        0,
        0
      ],
      "cmd": "sketch3d.add_text",
      "height": 5,
      "plane": "xy",
      "sketch": "F1",
      "text": "A"
    }
  ],
  "properties": {
    "align": {
      "description": "Horizontal alignment",
      "enum": [
        "left",
        "center",
        "right"
      ],
      "type": "string"
    },
    "angle": {
      "description": "Its angle, radians",
      "type": "number"
    },
    "at": {
      "description": "Its anchor (a text has no point there): [x, y, z] in the sketch's frame (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "bold": {
      "default": false,
      "description": "Bold",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch3d.add_text"
    },
    "font": {
      "description": "An installed font's family",
      "type": "string"
    },
    "frame": {
      "description": "The frame's opposite corner: a text in a frame: [x, y, z] in the sketch's frame (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "height": {
      "description": "Its height, mm",
      "type": "number"
    },
    "italic": {
      "default": false,
      "description": "Italic",
      "type": "boolean"
    },
    "plane": {
      "description": "The plane the shape lies on, through its first point given: a frame plane (xy, yz or zx), or a rotated plane {\"x\": [x, y, z], \"normal\": [x, y, z]}",
      "oneOf": [
        {
          "enum": [
            "xy",
            "yz",
            "zx"
          ],
          "type": "string"
        },
        {
          "properties": {
            "normal": {
              "type": "array"
            },
            "x": {
              "type": "array"
            }
          },
          "required": [
            "x",
            "normal"
          ],
          "type": "object"
        }
      ]
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "text": {
      "description": "The text",
      "type": "string"
    },
    "valign": {
      "description": "Vertical alignment",
      "enum": [
        "baseline",
        "bottom",
        "middle",
        "top"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "text",
    "at",
    "plane",
    "height"
  ],
  "title": "sketch3d.add_text",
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

3D sketch commands > Drawing in a 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.add_text` | `text`, `at` [x, y, z] (the anchor, a place), `plane`, `height` (a plain number, mm); `frame` [x, y, z] (the frame's opposite corner, a place: a text in a frame), `angle`, `font`, `bold`, `italic`, `align`, `valign` | `made` [`t5`], `texts`; `Add Text`. A 3D sketch's text has no path, and no command edits it after it is made |

#### Sketch commands > Sketch texts and QR codes > QR codes

A 3D sketch's text (`sketch3d.add_text`) takes plain numbers: the 3D
Sketch Palette's Text Height is a plain field without the fx button that
evaluates what is typed once, its place is a click, and a 3D sketch has
no command that edits a text, so there is no panel where a kept formula
would show again.

#### Sketch commands > Sketch texts and QR codes > Text on a path across the curve

Without `path.valign`, `above` decides (`true`, the default, the
baseline; `false` the top; `TextPath::on_curve`). With it, `path.valign`
wins and `above` is not written. The text's own `valign` applies to a text
without a path and is ignored on one (a framed text moved onto a path
keeps its `valign: top`, and the path places it). The `.f3d` import writes
`above: false` only. In the Edit Text panel Vertical Alignment is shown
also while a path is picked, and then edits `path.valign` (the choice
filled from it, else from `above`). `sketch3d.add_text` has no path.
