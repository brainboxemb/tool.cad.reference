{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "occurrence.enable",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/occurrence.enable.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/occurrence.enable.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/occurrence.enable.json)

## Input JSON Schema

\`occurrence.enable\`: turn placements on or off. A disabled placement, with everything inside it, is drawn see-through; a click on its faces goes through to an enabled part behind it, while its edges and vertices stay pickable. It still counts in mass, the bill of materials and joints. Saved with the design and undone like any other change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | \`true\` turns them on, \`false\` off. |  |
| ` paths ` | [` PlacementPaths `](#input-json-schema-type-placementpaths) | Yes | The placements, each by its occurrence ids from the design down. |  |


### Referenced types

#### Input JSON Schema type FoldPath

` array ` of (` integer `)

A placement, by the occurrence ids from the design down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type PlacementPaths

` array ` of ([` FoldPath `](#input-json-schema-type-foldpath))

Placements, each by the occurrence ids from the design down; each with its descendants. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — [` FoldPath `](#input-json-schema-type-foldpath)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "FoldPath": {
      "description": "A placement, by the occurrence ids from the design down.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "PlacementPaths": {
      "description": "Placements, each by the occurrence ids from the design down; each with its descendants.",
      "items": {
        "$ref": "#/$defs/FoldPath"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`occurrence.enable`: turn placements on or off. A disabled placement, with everything inside\nit, is drawn see-through; a click on its faces goes through to an enabled part behind it,\nwhile its edges and vertices stay pickable. It still counts in mass, the bill of materials\nand joints. Saved with the design and undone like any other change.",
  "properties": {
    "enabled": {
      "description": "`true` turns them on, `false` off.",
      "type": "boolean"
    },
    "paths": {
      "$ref": "#/$defs/PlacementPaths",
      "description": "The placements, each by its occurrence ids from the design down."
    }
  },
  "required": [
    "paths",
    "enabled"
  ],
  "title": "OccurrenceEnableParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`occurrence.enable\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` integer ` | Yes | How many of the placements changed (those already as asked are not counted). | minimum: ` 0 `; format: ` "uint" ` |
| ` disabled_occurrences ` | ` array ` of (` array ` of (` integer `)) | Yes | Every placement turned off now, by occurrence path. |  |
| ` enabled ` | ` boolean ` | Yes | What was asked for. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` disabled_occurrences `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `occurrence.enable` returns.",
  "properties": {
    "changed": {
      "description": "How many of the placements changed (those already as asked are not counted).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "disabled_occurrences": {
      "description": "Every placement turned off now, by occurrence path.",
      "items": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": "array"
    },
    "enabled": {
      "description": "What was asked for.",
      "type": "boolean"
    },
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
    }
  },
  "required": [
    "enabled",
    "changed",
    "disabled_occurrences"
  ],
  "title": "OccurrenceEnableResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
paths: [[occurrence ids]] (exact placements, each with everything inside it), enabled: bool. A disabled placement is drawn see-through and a click on its faces goes through to an enabled part behind it (on its own it still picks); its edges and vertices stay pickable for sketches and references. It still counts in mass, the bill of materials and joints. Saved with the design and undone like any other change
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "occurrence.enable",
  "label": "Enable/Disable",
  "panel": "",
  "params": "paths: [[occurrence ids]] (exact placements, each with everything inside it), enabled: bool. A disabled placement is drawn see-through and a click on its faces goes through to an enabled part behind it (on its own it still picks); its edges and vertices stay pickable for sketches and references. It still counts in mass, the bill of materials and joints. Saved with the design and undone like any other change",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
