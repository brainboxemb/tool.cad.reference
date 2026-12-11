{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.table.inspect",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.table.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.table.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.table.inspect.json)

## Input JSON Schema

What \`drawing.table.inspect\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` table ` | [` DrawingTableId `](#input-json-schema-type-drawingtableid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingTableId

` string `

A table's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingTableId": {
      "description": "A table's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.table.inspect` takes.",
  "properties": {
    "table": {
      "$ref": "#/$defs/DrawingTableId"
    }
  },
  "required": [
    "table"
  ],
  "title": "InspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.table.inspect\` returns: where a table sits and what it shows, or why it can't draw.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` listed ` | ` integer ` | Yes | The rows it lists before its filter. | minimum: ` 0 `; format: ` "uint" ` |
| ` sheet ` | ` string ` | Yes |  |  |
| ` status ` | ` string ` | Yes | \`ok\`, or \`failed\` with why. |  |
| ` table ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` outline_mm ` | ` array \| null ` | No | \`\[x0, y0, x1, y1\]\` on the sheet. | minItems: ` 4 `; maxItems: ` 4 ` |
| ` overrides ` | ` array ` of ([` InspectOverride `](#output-json-schema-type-inspectoverride)) | No |  |  |
| ` rows ` | ` array ` of ([` InspectRow `](#output-json-schema-type-inspectrow)) | No | The rows it shows, in their order. |  |
| ` warnings ` | ` array ` of ([` InspectWarning `](#output-json-schema-type-inspectwarning)) | No |  |  |
| ` why ` | ` string \| null ` | No |  |  |


### Structure: ` outline_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` overrides `

- ` Array item ` — [` InspectOverride `](#output-json-schema-type-inspectoverride)

### Structure: ` rows `

- ` Array item ` — [` InspectRow `](#output-json-schema-type-inspectrow)

### Structure: ` warnings `

- ` Array item ` — [` InspectWarning `](#output-json-schema-type-inspectwarning)

### Referenced types

#### Output JSON Schema type InspectOverride

` object `

One cell an override shows in place of its value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` column ` | ` string ` | Yes |  |  |
| ` replaced ` | ` string ` | Yes |  |  |
| ` row ` | ` string ` | Yes |  |  |
| ` text ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectRow

` object `

One row of a table placed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | ` string ` | Yes | What an override names it by. |  |
| ` rect_mm ` | ` array ` of (` number `) | Yes | \`\[x0, y0, x1, y1\]\` on the sheet. | minItems: ` 4 `; maxItems: ` 4 ` |
| ` balloons ` | ` integer \| null ` | No | How many balloons point at it: a parts list's only. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectWarning

` object `

One cell whose text doesn't fit its column.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` column ` | ` string ` | Yes |  |  |
| ` warning ` | ` string ` | Yes | \`width\`: a word wider than the column; \`height\`: more lines than the row holds; \`chars\`: more characters than the fit allows. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` row ` | ` string \| null ` | No | Its row's key; none in the heading. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "InspectOverride": {
      "description": "One cell an override shows in place of its value.",
      "properties": {
        "column": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "replaced": {
          "type": "string"
        },
        "row": {
          "type": "string"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "row",
        "column",
        "text",
        "replaced"
      ],
      "type": "object"
    },
    "InspectRow": {
      "description": "One row of a table placed.",
      "properties": {
        "balloons": {
          "description": "How many balloons point at it: a parts list's only.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "key": {
          "description": "What an override names it by.",
          "type": "string"
        },
        "rect_mm": {
          "description": "`[x0, y0, x1, y1]` on the sheet.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": "array"
        }
      },
      "required": [
        "key",
        "rect_mm"
      ],
      "type": "object"
    },
    "InspectWarning": {
      "description": "One cell whose text doesn't fit its column.",
      "properties": {
        "column": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "row": {
          "description": "Its row's key; none in the heading.",
          "type": [
            "string",
            "null"
          ]
        },
        "warning": {
          "description": "`width`: a word wider than the column; `height`: more lines than the row holds; `chars`: more\ncharacters than the fit allows.",
          "type": "string"
        }
      },
      "required": [
        "column",
        "warning"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.table.inspect` returns: where a table sits and what it shows, or why it can't draw.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "listed": {
      "description": "The rows it lists before its filter.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "outline_mm": {
      "description": "`[x0, y0, x1, y1]` on the sheet.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": [
        "array",
        "null"
      ]
    },
    "overrides": {
      "items": {
        "$ref": "#/$defs/InspectOverride"
      },
      "type": "array"
    },
    "rows": {
      "description": "The rows it shows, in their order.",
      "items": {
        "$ref": "#/$defs/InspectRow"
      },
      "type": "array"
    },
    "sheet": {
      "type": "string"
    },
    "status": {
      "description": "`ok`, or `failed` with why.",
      "type": "string"
    },
    "table": {
      "type": "string"
    },
    "warnings": {
      "items": {
        "$ref": "#/$defs/InspectWarning"
      },
      "type": "array"
    },
    "why": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "table",
    "sheet",
    "status",
    "listed"
  ],
  "title": "InspectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
table: its id → {table, sheet, status: ok|failed, why?, outline_mm?: [x0, y0, x1, y1] on the sheet, rows?: [{key, rect_mm, balloons?: how many point at it}] those it shows, listed: how many before its filter, overrides?: [{row, column, text, replaced}], warnings?: [{row?, column, warning: width|height|chars}]}, laid out in the drawing's font as the sheet draws it. Read-only; a parts list showing a mass weighs the design.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.table.inspect",
  "label": "Inspect Table",
  "panel": "",
  "params": "table: its id → {table, sheet, status: ok|failed, why?, outline_mm?: [x0, y0, x1, y1] on the sheet, rows?: [{key, rect_mm, balloons?: how many point at it}] those it shows, listed: how many before its filter, overrides?: [{row, column, text, replaced}], warnings?: [{row?, column, warning: width|height|chars}]}, laid out in the drawing's font as the sheet draws it. Read-only; a parts list showing a mass weighs the design.",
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
| [0.61.0](../../0.61.0/commands/drawing.table.inspect.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.table.inspect.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.table.inspect.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.table.inspect.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.table.inspect.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.table.inspect.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.table.inspect.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.table.inspect.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.table.inspect.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
