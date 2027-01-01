{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.balloon.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.balloon.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.balloon.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.balloon.edit.json)

## Input JSON Schema

What \`drawing.balloon.edit\` takes: the balloon, and what to change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` balloon ` | [` DrawingBalloonId `](#input-json-schema-type-drawingballoonid) | Yes |  |  |
| ` set ` | [` BalloonSet `](#input-json-schema-type-balloonset) | Yes |  |  |


### Referenced types

#### Input JSON Schema type BalloonSet

` object `

What \`drawing.balloon.edit\` changes, each only when given. The part a balloon numbers stays: to number another part, add a new one.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` along ` | ` number \| null ` | No | Where its arrow ends along its edge (0 to 1), or \`null\` for the edge's middle. | format: ` "double" ` |
| ` at ` | ` array ` of (` number `) | No | The balloon's centre on paper, in millimetres from the view's centre, as add takes it. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` parts_list ` | [` DrawingTableId `](#input-json-schema-type-drawingtableid) \| ` null ` | No | The parts list it reads, or \`null\` to read its sheet's only one, else the drawing's. |  |
| ` tip ` | ` array \| null ` | No | Manual arrow tip position on paper, in millimetres from its view's centre, or \`null\` to return the arrow tip to its edge. | minItems: ` 2 `; maxItems: ` 2 ` |


#### Input JSON Schema type DrawingBalloonId

` string `

A balloon's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingTableId

` string `

A table's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BalloonSet": {
      "additionalProperties": false,
      "description": "What `drawing.balloon.edit` changes, each only when given. The part a balloon numbers stays: to\nnumber another part, add a new one.",
      "properties": {
        "along": {
          "description": "Where its arrow ends along its edge (0 to 1), or `null` for the edge's middle.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "at": {
          "description": "The balloon's centre on paper, in millimetres from the view's centre, as add takes it.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "parts_list": {
          "anyOf": [
            {
              "$ref": "#/$defs/DrawingTableId"
            },
            {
              "type": "null"
            }
          ],
          "description": "The parts list it reads, or `null` to read its sheet's only one, else the drawing's."
        },
        "tip": {
          "description": "Manual arrow tip position on paper, in millimetres from its view's centre, or `null` to\nreturn the arrow tip to its edge.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "DrawingBalloonId": {
      "description": "A balloon's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingTableId": {
      "description": "A table's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.balloon.edit` takes: the balloon, and what to change.",
  "properties": {
    "balloon": {
      "$ref": "#/$defs/DrawingBalloonId"
    },
    "set": {
      "$ref": "#/$defs/BalloonSet"
    }
  },
  "required": [
    "balloon",
    "set"
  ],
  "title": "EditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.balloon.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` balloon ` | ` string ` | Yes |  |  |
| ` changed ` | ` array ` of (` string `) | Yes | The fields the edit changed. |  |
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
  "description": "What `drawing.balloon.edit` returns.",
  "properties": {
    "balloon": {
      "type": "string"
    },
    "changed": {
      "description": "The fields the edit changed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "balloon",
    "changed"
  ],
  "title": "EditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
balloon: its id; set: {at?: [x, y], the balloon's centre on paper in mm from the view's centre, tip?: [x, y] or null (manual arrow tip on paper in mm from the view's centre, or null to return it to its edge), along?: 0..1 or null, parts_list?: a table's id, or null to read the only list} → {balloon, changed: [fields]}. The part it numbers stays: to number another part, add a new one. One undo step, none when nothing changes; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.balloon.edit",
  "label": "Edit Balloon",
  "panel": "",
  "params": "balloon: its id; set: {at?: [x, y], the balloon's centre on paper in mm from the view's centre, tip?: [x, y] or null (manual arrow tip on paper in mm from the view's centre, or null to return it to its edge), along?: 0..1 or null, parts_list?: a table's id, or null to read the only list} → {balloon, changed: [fields]}. The part it numbers stays: to number another part, add a new one. One undo step, none when nothing changes; no model is evaluated.",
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
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | input: modified |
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
