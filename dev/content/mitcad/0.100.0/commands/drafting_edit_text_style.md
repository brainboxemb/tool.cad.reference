{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_edit_text_style",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_edit_text_style.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_edit_text_style.json)

2D drafting \> Texts, multileaders, tables and text styles \> \`drafting\_edit\_text\_style\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_edit_text_style.json)

## Native command JSON Schema

Changes a text style of a drawing's 2D drafting (mitcad#4744) in one undo step: the fields given, checked all first. Standard keeps its name. A single-line text copies the width factor and oblique angle when written; a multiline text takes them when drawn. Result: drawing, style. Its reference: model\_reference \{"command": "drafting\_edit\_text\_style"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_edit_text_style" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` style ` | ` string ` | Yes | The style, by name (any case) or handle |  |
| ` backwards ` | ` boolean ` | No | Mirrored left to right |  |
| ` big_font ` | ` string ` | No | A shape font's big font file |  |
| ` current ` | ` boolean ` | No | Make it the current text style, the one new texts are written in |  |
| ` font ` | ` string ` | No | A font file (.ttf, .otf, .shx) or an installed family; empty for the sheets' font |  |
| ` height ` | ` number ` | No | Its fixed height in the drawing's unit; 0 lets each text give its own | minimum: ` 0 ` |
| ` name ` | ` string ` | No | A new name |  |
| ` oblique ` | ` number ` | No | The letters' slant in radians, at most 85° either way | minimum: ` -1.4835298641951802 `; maximum: ` 1.4835298641951802 ` |
| ` upside_down ` | ` boolean ` | No | Mirrored top to bottom |  |
| ` width_factor ` | ` number ` | No | The letters' width, 1 as the font has it | maximum: ` 100 `; exclusiveMinimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_edit_text_style",
    "drawing": "D1",
    "font": "DejaVu Sans",
    "height": 3.5,
    "style": "Notes",
    "width_factor": 0.8
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a text style of a drawing's 2D drafting (mitcad#4744) in one undo step: the fields given, checked all first. Standard keeps its name. A single-line text copies the width factor and oblique angle when written; a multiline text takes them when drawn. Result: drawing, style. Its reference: model_reference {\"command\": \"drafting_edit_text_style\"}.",
  "examples": [
    {
      "cmd": "drafting_edit_text_style",
      "drawing": "D1",
      "font": "DejaVu Sans",
      "height": 3.5,
      "style": "Notes",
      "width_factor": 0.8
    }
  ],
  "properties": {
    "backwards": {
      "description": "Mirrored left to right",
      "type": "boolean"
    },
    "big_font": {
      "description": "A shape font's big font file",
      "type": "string"
    },
    "cmd": {
      "const": "drafting_edit_text_style"
    },
    "current": {
      "description": "Make it the current text style, the one new texts are written in",
      "type": "boolean"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "font": {
      "description": "A font file (.ttf, .otf, .shx) or an installed family; empty for the sheets' font",
      "type": "string"
    },
    "height": {
      "description": "Its fixed height in the drawing's unit; 0 lets each text give its own",
      "minimum": 0,
      "type": "number"
    },
    "name": {
      "description": "A new name",
      "type": "string"
    },
    "oblique": {
      "description": "The letters' slant in radians, at most 85° either way",
      "maximum": 1.4835298641951802,
      "minimum": -1.4835298641951802,
      "type": "number"
    },
    "style": {
      "description": "The style, by name (any case) or handle",
      "type": "string"
    },
    "upside_down": {
      "description": "Mirrored top to bottom",
      "type": "boolean"
    },
    "width_factor": {
      "description": "The letters' width, 1 as the font has it",
      "exclusiveMinimum": 0,
      "maximum": 100,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "style"
  ],
  "title": "drafting_edit_text_style",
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

#### `drafting_edit_text_style`

```json
{"cmd": "drafting_edit_text_style", "drawing": "D1", "style": "Notes",
 "font": "DejaVu Sans", "height": 3.5, "width_factor": 0.8, "oblique": 0.26}
```

- `style` by name or handle; `name`, `font`, `big_font`, `height` (0 or
  more), `width_factor` (above 0, at most 100), `oblique` (radians, at
  most 85° either way), `backwards`, `upside_down`, `current`: those
  given, checked all first.
- One undo step, `Edit text style Notes of Drawing1`. Answer: `drawing`,
  `style`.
