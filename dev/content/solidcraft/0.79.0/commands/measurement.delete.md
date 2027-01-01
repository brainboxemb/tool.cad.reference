{
  "referenceBackend": "solidcraft",
  "referenceCategory": "measurement",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "measurement.delete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/measurement.delete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/measurement.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/measurement.delete.json)

## Input JSON Schema

Delete a kept measurement.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` measurement ` | ` integer ` | Yes | The measurement's id. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete a kept measurement.",
  "properties": {
    "measurement": {
      "description": "The measurement's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "measurement"
  ],
  "title": "MeasurementDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`measurement.delete\`: the id that was removed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `measurement.delete`: the id that was removed.",
  "properties": {
    "deleted": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "deleted"
  ],
  "title": "MeasurementDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
measurement: id → deleted: id
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "measurement.delete",
  "label": "Delete Kept Measurement",
  "panel": "",
  "params": "measurement: id → deleted: id",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
