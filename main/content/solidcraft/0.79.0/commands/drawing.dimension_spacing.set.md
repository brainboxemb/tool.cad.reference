{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension_spacing.set",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.dimension_spacing.set.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.dimension_spacing.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.dimension_spacing.set.json)

## Input JSON Schema

What \`drawing.dimension\_spacing.set\` takes: the drawing's dimension spacing, on paper, in millimetres. Left out, it keeps its value.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` offset_mm ` | ` number \| null ` | No | How far a new dimension's line sits from what it measures when add is given no offset or drag: more than 0, at most 5000. | default: ` null `; format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.dimension_spacing.set` takes: the drawing's dimension spacing, on paper, in\nmillimetres. Left out, it keeps its value.",
  "properties": {
    "offset_mm": {
      "default": null,
      "description": "How far a new dimension's line sits from what it measures when add is given no offset or\ndrag: more than 0, at most 5000.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "SpacingParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.dimension\_spacing.set\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes | The fields this call changed. |  |
| ` own ` | ` boolean ` | Yes | Whether the drawing keeps a spacing of its own; false: the default, saved as nothing. |  |
| ` spacing ` | ` not specified ` | Yes | The spacing the drawing places new dimensions at now, in millimetres. |  |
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
  "description": "What `drawing.dimension_spacing.set` returns.",
  "properties": {
    "changed": {
      "description": "The fields this call changed.",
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
      "description": "Whether the drawing keeps a spacing of its own; false: the default, saved as nothing.",
      "type": "boolean"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "spacing": {
      "description": "The spacing the drawing places new dimensions at now, in millimetres."
    }
  },
  "required": [
    "spacing",
    "own",
    "changed"
  ],
  "title": "SpacingResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
offset_mm?: how far a new dimension's line sits from what it measures, on paper, when add is given no offset or drag: more than 0, at most 5000 (default 10) → {spacing: {offset_mm}, own: whether the drawing keeps a spacing of its own (false: the default, saved as nothing), changed: [fields]}. A dimension already placed keeps its offset. With no offset it changes nothing and answers the spacing. One undo step if changed.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.dimension_spacing.set",
  "label": "Set Dimension Spacing",
  "panel": "",
  "params": "offset_mm?: how far a new dimension's line sits from what it measures, on paper, when add is given no offset or drag: more than 0, at most 5000 (default 10) → {spacing: {offset_mm}, own: whether the drawing keeps a spacing of its own (false: the default, saved as nothing), changed: [fields]}. A dimension already placed keeps its offset. With no offset it changes nothing and answers the spacing. One undo step if changed.",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
