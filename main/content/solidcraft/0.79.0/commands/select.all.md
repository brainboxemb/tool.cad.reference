{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "select.all",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/select.all.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/select.all.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/select.all.json)

## Input JSON Schema

\`select.all\`: in an open sketch it selects every curve of that sketch, construction curves too, and every point of it that is on no curve; projected geometry and the sketch's origin are left out. With a drawing open and the model not focused it selects the views, dimensions, balloons, notes and tables on one of its sheets; placed images require explicit selection. Otherwise it selects every shown body. It replaces the selection; refused when that would be more than 10,000 items. Not an undo step. Ctrl+A (Cmd+A).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheet ` | ` string \| null ` | No | With a drawing open and the model not focused: the sheet, by its id or its one name. Default: the drawing's first sheet. Refused otherwise. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`select.all`: in an open sketch it selects every curve of that sketch, construction curves\ntoo, and every point of it that is on no curve; projected geometry and the sketch's origin are\nleft out. With a drawing open and the model not focused it selects the views, dimensions,\nballoons, notes and tables on one of its sheets; placed images require explicit selection.\nOtherwise it selects every shown body. It replaces the selection; refused when that\nwould be more than 10,000 items. Not an undo step. Ctrl+A (Cmd+A).",
  "properties": {
    "sheet": {
      "default": null,
      "description": "With a drawing open and the model not focused: the sheet, by its id or its one name.\nDefault: the drawing's first sheet. Refused otherwise.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "SelectAllParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.set\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selected ` | ` integer ` | Yes | How many items are selected now. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.set` returns.",
  "properties": {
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
    "selected": {
      "description": "How many items are selected now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "selected"
  ],
  "title": "SelectSetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet?: with a drawing open, no sketch open and the model not focused, the sheet by its id or its one name (default: the drawing's first sheet; refused otherwise) → selected: how many items are selected now. Replaces the selection: in an open sketch, its curves (construction ones too) and its points on no curve, not projected geometry or the origin; else, with a drawing open and the model not focused, the views, dimensions, balloons, notes, revision tags and tables on that sheet (not placed images); else every shown body. Refused past 10,000 sketch or drawing items; not an undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.all",
  "label": "Select All",
  "panel": "",
  "params": "sheet?: with a drawing open, no sketch open and the model not focused, the sheet by its id or its one name (default: the drawing's first sheet; refused otherwise) → selected: how many items are selected now. Replaces the selection: in an open sketch, its curves (construction ones too) and its points on no curve, not projected geometry or the origin; else, with a drawing open and the model not focused, the views, dimensions, balloons, notes, revision tags and tables on that sheet (not placed images); else every shown body. Refused past 10,000 sketch or drawing items; not an undo step",
  "ribbon": [],
  "shortcut": "Ctrl+A",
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
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
