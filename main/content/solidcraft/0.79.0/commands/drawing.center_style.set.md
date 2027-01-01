{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_style.set",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.center_style.set.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.center_style.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.center_style.set.json)

## Input JSON Schema

The drawing's centre style: each length on paper, in millimetres, and where centre marks and lines break. One left out keeps its value.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` break_at_text ` | ` boolean \| null ` | No | Whether every other annotation that carries text breaks a centre mark or line too, as a dimension's text does: notes, balloons, GD&T, view labels, detail and section letters, symbols' text and revision tags. | default: ` null ` |
| ` break_mm ` | ` number \| null ` | No | The break each side of a dimension's line or text that a centre mark or line crosses. | default: ` null `; format: ` "double" ` |
| ` breaks ` | ` string ` | No | What of a dimension breaks a centre mark or line: \`text\_and\_lines\` (the default) or \`text\`. | enum: ` ["text_and_lines", "text"] ` |
| ` extension_mm ` | ` number \| null ` | No | How far automatic centre marks and lines run past their circle or ends, and where the Center Mark and Center Line tools start. | default: ` null `; format: ` "double" ` |
| ` gap_mm ` | ` number \| null ` | No | The gap between a centre mark's small cross and its arms; 0 for one stroke each way. | default: ` null `; format: ` "double" ` |
| ` mark_mm ` | ` number \| null ` | No | The small cross's size, end to end, drawn once a mark has a gap. | default: ` null `; format: ` "double" ` |
| ` pitch_text ` | ` string \| null ` | No | The text a new pitch circle dimension starts with, \`\{value\}\` standing for its measured diameter or radius; \`null\` for the default, \`\{value\} PCD\`. Placed dimensions keep their own. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The drawing's centre style: each length on paper, in millimetres, and where centre marks and lines\nbreak. One left out keeps its value.",
  "properties": {
    "break_at_text": {
      "default": null,
      "description": "Whether every other annotation that carries text breaks a centre mark or line too, as a\ndimension's text does: notes, balloons, GD&T, view labels, detail and section letters, symbols'\ntext and revision tags.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "break_mm": {
      "default": null,
      "description": "The break each side of a dimension's line or text that a centre mark or line crosses.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "breaks": {
      "description": "What of a dimension breaks a centre mark or line: `text_and_lines` (the default) or `text`.",
      "enum": [
        "text_and_lines",
        "text"
      ],
      "type": "string"
    },
    "extension_mm": {
      "default": null,
      "description": "How far automatic centre marks and lines run past their circle or ends, and where the Center\nMark and Center Line tools start.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "gap_mm": {
      "default": null,
      "description": "The gap between a centre mark's small cross and its arms; 0 for one stroke each way.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "mark_mm": {
      "default": null,
      "description": "The small cross's size, end to end, drawn once a mark has a gap.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "pitch_text": {
      "description": "The text a new pitch circle dimension starts with, `{value}` standing for its measured\ndiameter or radius; `null` for the default, `{value} PCD`. Placed dimensions keep their own.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "StyleParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes | The lengths, breaks, and \`pitch\_text\`, this call changed. |  |
| ` own ` | ` boolean ` | Yes | Whether the drawing keeps a style of its own; false: the default, saved as nothing. |  |
| ` style ` | ` not specified ` | Yes | The style the drawing's centre marks and lines are drawn in now, each length in millimetres, \`breaks\` and \`break\_at\_text\`, and \`pitch\_text\`, the text a new pitch circle dimension starts with. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "changed": {
      "description": "The lengths, breaks, and `pitch_text`, this call changed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "own": {
      "description": "Whether the drawing keeps a style of its own; false: the default, saved as nothing.",
      "type": "boolean"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "style": {
      "description": "The style the drawing's centre marks and lines are drawn in now, each length in millimetres,\n`breaks` and `break_at_text`, and `pitch_text`, the text a new pitch circle dimension starts\nwith."
    }
  },
  "required": [
    "style",
    "own",
    "changed"
  ],
  "title": "StyleResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
extension_mm?: how far automatic centre marks and lines run past their circle or ends, on paper, and where the Center Mark and Center Line tools start; gap_mm?: the gap between a centre mark's small cross and its arms (0: one stroke each way through the centre); mark_mm?: the small cross's size end to end, drawn once there is a gap; break_mm?: the break each side of a dimension's line or text that a centre mark or line crosses. Each 0 to 5000 mm; one left out keeps its value. breaks?: text_and_lines (the default) or text, where a centre mark or line runs on through a dimension's lines; break_at_text?: true to break them at every other annotation that carries text too: notes, balloons, GD&T frames and datum boxes, view labels, detail and section letters, placed symbols' text and revision tags, not tables (default false). pitch_text?: the text a new pitch circle dimension starts with, {value} being its number (null: the default, {value} PCD); placed ones keep their own → {style: {extension_mm, gap_mm, mark_mm, break_mm, breaks, break_at_text, pitch_text}, own: whether the drawing keeps a style of its own (false: the default, saved as nothing), changed: [lengths, breaks, break_at_text and pitch_text]}. A manual mark or line keeps its own overshoot. With nothing given it changes nothing and answers the style. One undo step if changed.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.center_style.set",
  "label": "Set Center Mark Style",
  "panel": "",
  "params": "extension_mm?: how far automatic centre marks and lines run past their circle or ends, on paper, and where the Center Mark and Center Line tools start; gap_mm?: the gap between a centre mark's small cross and its arms (0: one stroke each way through the centre); mark_mm?: the small cross's size end to end, drawn once there is a gap; break_mm?: the break each side of a dimension's line or text that a centre mark or line crosses. Each 0 to 5000 mm; one left out keeps its value. breaks?: text_and_lines (the default) or text, where a centre mark or line runs on through a dimension's lines; break_at_text?: true to break them at every other annotation that carries text too: notes, balloons, GD&T frames and datum boxes, view labels, detail and section letters, placed symbols' text and revision tags, not tables (default false). pitch_text?: the text a new pitch circle dimension starts with, {value} being its number (null: the default, {value} PCD); placed ones keep their own → {style: {extension_mm, gap_mm, mark_mm, break_mm, breaks, break_at_text, pitch_text}, own: whether the drawing keeps a style of its own (false: the default, saved as nothing), changed: [lengths, breaks, break_at_text and pitch_text]}. A manual mark or line keeps its own overshoot. With nothing given it changes nothing and answers the style. One undo step if changed.",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
