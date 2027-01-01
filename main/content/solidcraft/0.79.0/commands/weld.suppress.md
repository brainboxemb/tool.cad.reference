{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.suppress",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.suppress.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.suppress.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.suppress.json)

## Input JSON Schema

Suppress welds or bring them back (W87): a suppressed weld keeps its settings, but no bead is built or drawn and its symbol is not shown.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ids ` | ` array ` of (` integer `) | Yes | Weld identities returned by weld.create. |  |
| ` suppressed ` | ` boolean ` | Yes | True: suppress them; false: build and show them again. |  |


### Structure: ` ids `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Suppress welds or bring them back (W87): a suppressed weld keeps its settings, but no bead is\nbuilt or drawn and its symbol is not shown.",
  "properties": {
    "ids": {
      "description": "Weld identities returned by weld.create.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "suppressed": {
      "description": "True: suppress them; false: build and show them again.",
      "type": "boolean"
    }
  },
  "required": [
    "ids",
    "suppressed"
  ],
  "title": "WeldSuppressParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The welds now suppressed or not.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ids ` | ` array ` of (` integer `) | Yes |  |  |
| ` suppressed ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` ids `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The welds now suppressed or not.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ids": {
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "suppressed": {
      "type": "boolean"
    }
  },
  "required": [
    "ids",
    "suppressed"
  ],
  "title": "WeldSuppressed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
ids: weld graphic identities; suppressed: bool (true: no bead built or drawn, no symbol; false: back) → ids, suppressed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "suppress",
  "id": "weld.suppress",
  "label": "Suppress Weld",
  "panel": "",
  "params": "ids: weld graphic identities; suppressed: bool (true: no bead built or drawn, no symbol; false: back) → ids, suppressed",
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
