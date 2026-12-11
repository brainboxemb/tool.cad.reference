{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.status",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.status.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.status.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.status.json)

## Input JSON Schema

Where the drawing open stands. It takes nothing.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Where the drawing open stands. It takes nothing.",
  "title": "DrawingStatusParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.status\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimensions ` | ` array ` of ([` DimensionStatusResult `](#output-json-schema-type-dimensionstatusresult)) | Yes | Each dimension, in id order. |  |
| ` views ` | ` array ` of ([` ViewStatusResult `](#output-json-schema-type-viewstatusresult)) | Yes | Each view of the drawing, in id order. |  |
| ` waiting ` | ` integer ` | Yes | How many views are out of date on the sheet page. An automatic drawing's scenes and exports draw from the model at once and don't change it. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` held ` | ` boolean ` | No | A deferred drawing: its views and dimensions out of date wait for \`drawing.update\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` dimensions `

- ` Array item ` — [` DimensionStatusResult `](#output-json-schema-type-dimensionstatusresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` views `

- ` Array item ` — [` ViewStatusResult `](#output-json-schema-type-viewstatusresult)

### Referenced types

#### Output JSON Schema type DimensionStatusResult

` object `

One dimension, in the words \`drawing.dimension.inspect\` uses.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | ` string ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` out_of_date ` | ` boolean ` | No | Its sheet shows it as it last was, or not at all: its view is out of date, or it was read from another model or record than it has now. |  |
| ` why ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type ViewStatusResult

` object `

One view: \`current\`, \`out\_of\_date\`, \`placeholder\` or \`failed\`, with why for the last two.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheet ` | ` string ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DimensionStatusResult": {
      "description": "One dimension, in the words `drawing.dimension.inspect` uses.",
      "properties": {
        "dimension": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "out_of_date": {
          "description": "Its sheet shows it as it last was, or not at all: its view is out of date, or it was read from\nanother model or record than it has now.",
          "type": "boolean"
        },
        "status": {
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "dimension",
        "status"
      ],
      "type": "object"
    },
    "ViewStatusResult": {
      "description": "One view: `current`, `out_of_date`, `placeholder` or `failed`, with why for the last two.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": [
            "string",
            "null"
          ]
        },
        "sheet": {
          "type": "string"
        },
        "status": {
          "type": "string"
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "sheet",
        "status"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.status` returns.",
  "properties": {
    "dimensions": {
      "description": "Each dimension, in id order.",
      "items": {
        "$ref": "#/$defs/DimensionStatusResult"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "held": {
      "description": "A deferred drawing: its views and dimensions out of date wait for `drawing.update`.",
      "type": "boolean"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "views": {
      "description": "Each view of the drawing, in id order.",
      "items": {
        "$ref": "#/$defs/ViewStatusResult"
      },
      "type": "array"
    },
    "waiting": {
      "description": "How many views are out of date on the sheet page. An automatic drawing's scenes and exports\ndraw from the model at once and don't change it.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "views",
    "dimensions",
    "waiting"
  ],
  "title": "DrawingStatusResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ {views: [{view, sheet, status: current|out_of_date|placeholder|failed, reason?}], dimensions: [{dimension, status: ok|overridden|ambiguous|suppressed|lost|unmeasurable, why?, out_of_date?: true when its sheet shows it as it last was, or not at all}], waiting: how many views are out of date, held?: true when a deferred drawing's views or dimensions out of date wait for drawing.update}. current: drawn, from the model and with the settings the view has now. current, out_of_date and waiting say what the sheet page shows: the page draws the views one at a time. drawing.scene and an export of an automatic drawing draw every view from the model at once and record what they drew, so a view they drew whole reads current without a sheet page (the CLI, MCP); a view nothing has drawn since the model changed stays out_of_date. A dimension's status is its reading from the model now; out_of_date says the sheet doesn't show that yet: its view is out of date, or it was read from another model or record than it has now (as drawing.scene's out_of_date lists it). Balloons, centre marks and centre lines are read by their inspect commands. Read-only: nothing is drawn, and each body a dimension names is read once for the call.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.status",
  "label": "Drawing Status",
  "panel": "",
  "params": "→ {views: [{view, sheet, status: current|out_of_date|placeholder|failed, reason?}], dimensions: [{dimension, status: ok|overridden|ambiguous|suppressed|lost|unmeasurable, why?, out_of_date?: true when its sheet shows it as it last was, or not at all}], waiting: how many views are out of date, held?: true when a deferred drawing's views or dimensions out of date wait for drawing.update}. current: drawn, from the model and with the settings the view has now. current, out_of_date and waiting say what the sheet page shows: the page draws the views one at a time. drawing.scene and an export of an automatic drawing draw every view from the model at once and record what they drew, so a view they drew whole reads current without a sheet page (the CLI, MCP); a view nothing has drawn since the model changed stays out_of_date. A dimension's status is its reading from the model now; out_of_date says the sheet doesn't show that yet: its view is out of date, or it was read from another model or record than it has now (as drawing.scene's out_of_date lists it). Balloons, centre marks and centre lines are read by their inspect commands. Read-only: nothing is drawn, and each body a dimension names is read once for the call.",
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
| [0.61.0](../../0.61.0/commands/drawing.status.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.status.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.status.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.status.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.status.md) | metadata changed | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.status.md) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.status.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.status.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.status.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
