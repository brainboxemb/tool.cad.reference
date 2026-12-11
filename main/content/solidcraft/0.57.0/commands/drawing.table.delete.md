{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.table.delete",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.table.delete.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.table.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.table.delete.json)

## Input JSON Schema

What \`drawing.table.delete\` takes.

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
  "description": "What `drawing.table.delete` takes.",
  "properties": {
    "table": {
      "$ref": "#/$defs/DrawingTableId"
    }
  },
  "required": [
    "table"
  ],
  "title": "DeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.table.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` table ` | ` string ` | Yes |  |  |
| ` balloons ` | ` array ` of (` string `) | No | The balloons that named it, which name no list now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` balloons `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.table.delete` returns.",
  "properties": {
    "balloons": {
      "description": "The balloons that named it, which name no list now.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "table": {
      "type": "string"
    }
  },
  "required": [
    "table"
  ],
  "title": "DeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
table: its id → {table, balloons?: those that named it, which name no list now}. A sheet's delete counts the tables on it and takes them with `contents: delete`. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.table.delete",
  "label": "Delete Table",
  "panel": "",
  "params": "table: its id → {table, balloons?: those that named it, which name no list now}. A sheet's delete counts the tables on it and takes them with `contents: delete`. One undo step.",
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
| [0.61.0](../../0.61.0/commands/drawing.table.delete.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.table.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.table.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.table.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.table.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.table.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.table.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.table.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.table.delete.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
