{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "frame.end_plate.split",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/frame.end_plate.split.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/frame.end_plate.split.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/frame.end_plate.split.json)

Split Endplate Connector

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ends ` | ` array ` of (` integer `) | Yes | The numbers of the ends to move to the new type. | minItems: ` 1 `; maxItems: ` 256 ` |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes |  |  |


### Structure: ` ends `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `

### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "ends": {
      "description": "The numbers of the ends to move to the new type.",
      "items": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 256,
      "minItems": 1,
      "type": "array"
    },
    "feature": {
      "$ref": "#/$defs/FeatureRef"
    }
  },
  "required": [
    "feature",
    "ends"
  ],
  "title": "SplitParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`frame.end\_plate.split\` returns: the new Endplate Connector and its mark.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` mark ` | ` string ` | Yes |  |  |
| ` would_fail ` | ` array ` of (` string `) | Yes | The features that fail now because they used a moved plate's old name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` would_fail `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `frame.end_plate.split` returns: the new Endplate Connector and its mark.",
  "properties": {
    "feature": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mark": {
      "type": "string"
    },
    "would_fail": {
      "description": "The features that fail now because they used a moved plate's old name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "feature",
    "mark",
    "would_fail"
  ],
  "title": "SplitResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name of an Endplate Connector, ends: [number] (1–256; some of its ends, not all) → feature, mark, would_fail: [feature names] (those the moved plates' old names broke): a new Endplate Connector with the next free mark, a copy of the type and those ends, which leave the original; their plates take the new mark, and what is set on them (material, colour, mass, named selections) goes with them
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "end_plate",
  "id": "frame.end_plate.split",
  "label": "Split Endplate Connector",
  "panel": "",
  "params": "feature: id|name of an Endplate Connector, ends: [number] (1–256; some of its ends, not all) → feature, mark, would_fail: [feature names] (those the moved plates' old names broke): a new Endplate Connector with the next free mark, a copy of the type and those ends, which leave the original; their plates take the new mark, and what is set on them (material, colour, mass, named selections) goes with them",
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
| 0.79.0 (current) | metadata changed | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
