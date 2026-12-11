{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.set",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.set.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.set.json)

**Typed schema status:** Input — Available; Output — Native null.

[Recorded upstream source (7e2995b7)](https://github.com/tangency-labs/solidcraft/tree/7e2995b7b28dc8bde00ff9159c191839a95634f6)

## Input JSON Schema

Change the open drawing's own settings: one undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` font ` | ` string ` | No | The font family its text is set in, by name, never a file ("": the built-in font). |  |
| ` fraction_denominator ` | ` integer ` | No | For \`fractional\_inch\`: 2, 4, 8, 16, 32 or 64, the fraction a length is rounded to. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` language ` | ` string ` | No | Its content language, a BCP 47 tag. |  |
| ` length_format ` | ` string ` | No | How a dimension writes its length: \`decimal\`, or \`fractional\_inch\` (where the unit is the inch). |  |
| ` line_group ` | [` LineGroup `](#input-json-schema-type-linegroup) | No | The ISO 128 line group its lines are drawn in; a sheet or a view may choose another. |  |
| ` name ` | ` string ` | No |  |  |
| ` projection ` | ` string ` | No | Which every projected view follows. | enum: ` ["first", "third"] ` |
| ` revision_numbering ` | ` object ` | No | The number new revisions count from: rows already there stay as typed. |  |
| ` tangent_edges ` | [` TangentEdges `](#input-json-schema-type-tangentedges) | No | Whether its views draw tangent edges unless a view chooses: hide or show. |  |
| ` units ` | ` string ` | No | "follow\_model" (the model's unit), or one length unit such as "mm". |  |
| ` updates ` | ` string ` | No | When its views follow a changed model: automatic, or deferred (only on drawing.update). | enum: ` ["automatic", "deferred"] ` |
| ` view_letters_reuse ` | ` boolean ` | No | Whether a deleted view's letter is given again (true) or never (false). |  |


### Structure: ` revision_numbering `

- ` start ` — ` integer ` (required in this object): enum: ` [0, 1] `

### Referenced types

#### Input JSON Schema type LineGroup

` string `

An ISO 128 line group, by its wide line in millimetres. enum: ` ["0.25", "0.35", "0.5", "0.7", "1", "1.4", "2"] `


#### Input JSON Schema type TangentEdges

` string `

Edges where faces meet smoothly: hide (the default) or show. enum: ` ["hide", "show"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "LineGroup": {
      "description": "An ISO 128 line group, by its wide line in millimetres.",
      "enum": [
        "0.25",
        "0.35",
        "0.5",
        "0.7",
        "1",
        "1.4",
        "2"
      ],
      "type": "string"
    },
    "TangentEdges": {
      "description": "Edges where faces meet smoothly: hide (the default) or show.",
      "enum": [
        "hide",
        "show"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change the open drawing's own settings: one undo step.",
  "properties": {
    "font": {
      "description": "The font family its text is set in, by name, never a file (\"\": the built-in font).",
      "type": "string"
    },
    "fraction_denominator": {
      "description": "For `fractional_inch`: 2, 4, 8, 16, 32 or 64, the fraction a length is rounded to.",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": "integer"
    },
    "language": {
      "description": "Its content language, a BCP 47 tag.",
      "type": "string"
    },
    "length_format": {
      "description": "How a dimension writes its length: `decimal`, or `fractional_inch` (where the unit is the inch).",
      "type": "string"
    },
    "line_group": {
      "$ref": "#/$defs/LineGroup",
      "description": "The ISO 128 line group its lines are drawn in; a sheet or a view may choose another."
    },
    "name": {
      "type": "string"
    },
    "projection": {
      "description": "Which every projected view follows.",
      "enum": [
        "first",
        "third"
      ],
      "type": "string"
    },
    "revision_numbering": {
      "additionalProperties": false,
      "description": "The number new revisions count from: rows already there stay as typed.",
      "properties": {
        "start": {
          "enum": [
            0,
            1
          ],
          "type": "integer"
        }
      },
      "required": [
        "start"
      ],
      "type": "object"
    },
    "tangent_edges": {
      "$ref": "#/$defs/TangentEdges",
      "description": "Whether its views draw tangent edges unless a view chooses: hide or show."
    },
    "units": {
      "description": "\"follow_model\" (the model's unit), or one length unit such as \"mm\".",
      "type": "string"
    },
    "updates": {
      "description": "When its views follow a changed model: automatic, or deferred (only on drawing.update).",
      "enum": [
        "automatic",
        "deferred"
      ],
      "type": "string"
    },
    "view_letters_reuse": {
      "description": "Whether a deleted view's letter is given again (true) or never (false).",
      "type": "boolean"
    }
  },
  "title": "DrawingSetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
name?, language?: a BCP 47 tag, units?: "follow_model" or one length unit such as "mm", projection?: first or third (angle), which every projected view follows, updates?: automatic, or deferred: its views follow a changed model only on drawing.update, font?: the font family its text is set in, by name, never a file ("": the built-in font). line_group?: the ISO 128 line group its lines are drawn in, by its wide line: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2; a sheet or a view may choose another. tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly (a view's own choice wins). revision_numbering?: {start: 0 or 1}, the number new revisions count from: rows already there stay as typed. view_letters_reuse?: whether a deleted view's letter is given again (true, the default) or never (false). length_format?: how a dimension writes a length: decimal (the default), or fractional_inch, as 1 3/8 where the drawing's unit is the inch; fraction_denominator?: 2, 4, 8, 16 (the default), 32 or 64, what fractional_inch rounds to. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "settings",
  "id": "drawing.set",
  "label": "Drawing Settings",
  "panel": "",
  "params": "name?, language?: a BCP 47 tag, units?: \"follow_model\" or one length unit such as \"mm\", projection?: first or third (angle), which every projected view follows, updates?: automatic, or deferred: its views follow a changed model only on drawing.update, font?: the font family its text is set in, by name, never a file (\"\": the built-in font). line_group?: the ISO 128 line group its lines are drawn in, by its wide line: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2; a sheet or a view may choose another. tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly (a view's own choice wins). revision_numbering?: {start: 0 or 1}, the number new revisions count from: rows already there stay as typed. view_letters_reuse?: whether a deleted view's letter is given again (true, the default) or never (false). length_format?: how a dimension writes a length: decimal (the default), or fractional_inch, as 1 3/8 where the drawing's unit is the inch; fraction_denominator?: 2, 4, 8, 16 (the default), 32 or 64, what fractional_inch rounds to. One undo step.",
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
| [0.61.0](../../0.61.0/commands/drawing.set.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | input: modified |
| [0.56.0](../../0.56.0/commands/drawing.set.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/drawing.set.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.set.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.set.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.set.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.set.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.set.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/drawing.set.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
