{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.rollback",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.rollback.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.rollback.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.rollback.json)

## Input JSON Schema

Move the history marker: the features after it are not built, as if rolled back, and the selection is cleared. Give \`position\`, the number of features to keep active (or "end"), or \`feature\` to put the marker right after one. \`timeline.roll\_to\` does the same.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | Put the marker right after this feature, by id or name. Not with \`position\`; \`null\` is refused. |  |
| ` position ` | [` MarkerPosition `](#input-json-schema-type-markerposition) \| ` null ` | No | How many features stay active, or "end". Default: end, also when \`null\`. A \`position\` that is not \`null\` is refused with \`feature\`. |  |


### Structure: ` position `

- ` anyOf 1 ` — [` MarkerPosition `](#input-json-schema-type-markerposition)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type MarkerPosition

` number ` \| ` string `

The number of features to keep active (0 or more), as a number or as text holding one, or "end" (any case) for all of them. A number below 0 is refused. A fraction is cut to a whole number, and a number of features or more is the end.

- ` anyOf 1 ` — ` number `: minimum: ` 0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    },
    "MarkerPosition": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "minimum": 0,
          "type": "number"
        },
        {
          "type": "string"
        }
      ],
      "description": "The number of features to keep active (0 or more), as a number or as text holding one, or \"end\" (any case) for all of them. A number below 0 is refused. A fraction is cut to a whole number, and a number of features or more is the end."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move the history marker: the features after it are not built, as if rolled back, and the selection is cleared. Give `position`, the number of features to keep active (or \"end\"), or `feature` to put the marker right after one. `timeline.roll_to` does the same.",
  "not": {
    "properties": {
      "position": {
        "not": {
          "type": "null"
        }
      }
    },
    "required": [
      "feature",
      "position"
    ]
  },
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "Put the marker right after this feature, by id or name. Not with `position`; `null` is\nrefused."
    },
    "position": {
      "anyOf": [
        {
          "$ref": "#/$defs/MarkerPosition"
        },
        {
          "type": "null"
        }
      ],
      "description": "How many features stay active, or \"end\". Default: end, also when `null`. A `position`\nthat is not `null` is refused with `feature`."
    }
  },
  "title": "TimelineRollbackParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.rollback\` and \`timeline.roll\_to\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | ` integer ` | Yes | How many features the timeline holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` marker ` | ` integer ` | Yes | How many features are active now (before the marker); all of them at the end. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.rollback` and `timeline.roll_to` return.",
  "properties": {
    "features": {
      "description": "How many features the timeline holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "marker": {
      "description": "How many features are active now (before the marker); all of them at the end.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "marker",
    "features"
  ],
  "title": "TimelineMarkerResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
position: number of features to keep active, or "end" (omit = end) | feature: id|name (the marker goes right after it); give one of them, not both (a null position is not given)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rollback",
  "id": "timeline.rollback",
  "label": "Move Timeline Marker",
  "panel": "",
  "params": "position: number of features to keep active, or \"end\" (omit = end) | feature: id|name (the marker goes right after it); give one of them, not both (a null position is not given)",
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
