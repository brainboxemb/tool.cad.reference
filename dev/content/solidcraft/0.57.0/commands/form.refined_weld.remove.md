{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "form.refined_weld.remove",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/form.refined_weld.remove.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/form.refined_weld.remove.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/form.refined_weld.remove.json)

Remove Refined Form Weld

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "feature": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "feature"
  ],
  "title": "RemoveRefinedWeld",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "feature": {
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
    "feature"
  ],
  "title": "RemovedRefinedWeld",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: refined Weld feature ID. Removes the seam as one undoable edit and restores both source bodies when the result has no dependent features.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.refined_weld.remove",
  "label": "Remove Refined Form Weld",
  "panel": "",
  "params": "feature: refined Weld feature ID. Removes the seam as one undoable edit and restores both source bodies when the result has no dependent features.",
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
| [0.61.0](../../0.61.0/commands/form.refined_weld.remove.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/form.refined_weld.remove.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/form.refined_weld.remove.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/form.refined_weld.remove.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/form.refined_weld.remove.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
