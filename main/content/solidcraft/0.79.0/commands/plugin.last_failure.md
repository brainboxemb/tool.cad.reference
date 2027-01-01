{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "plugin.last_failure",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/plugin.last_failure.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/plugin.last_failure.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/plugin.last_failure.json)

## Input JSON Schema

Ask for the last failed run of the plugin whose run is under way (\`plugin.last\_failure\`).


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Ask for the last failed run of the plugin whose run is under way (`plugin.last_failure`).",
  "title": "LastFailureParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` failure ` | [` RunFailure `](#output-json-schema-type-runfailure) \| ` null ` | Yes | The calling plugin's last failed run, until a run of it succeeds; null when there is none or when no plugin run is under way. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` failure `

- ` anyOf 1 ` — [` RunFailure `](#output-json-schema-type-runfailure)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type RunFailure

` object `

One plugin's last failed run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at_ms ` | ` integer ` | Yes | When the run failed, in milliseconds since 1970-01-01 UTC. | minimum: ` 0 `; format: ` "uint64" ` |
| ` entry ` | ` string ` | Yes | The entry (command) that failed. |  |
| ` message ` | ` string ` | Yes | The reason, as the host reported it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RunFailure": {
      "description": "One plugin's last failed run.",
      "properties": {
        "at_ms": {
          "description": "When the run failed, in milliseconds since 1970-01-01 UTC.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "entry": {
          "description": "The entry (command) that failed.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The reason, as the host reported it.",
          "type": "string"
        }
      },
      "required": [
        "entry",
        "at_ms",
        "message"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "failure": {
      "anyOf": [
        {
          "$ref": "#/$defs/RunFailure"
        },
        {
          "type": "null"
        }
      ],
      "description": "The calling plugin's last failed run, until a run of it succeeds; null when there is none\nor when no plugin run is under way."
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
    "failure"
  ],
  "title": "LastFailureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
No parameters. For a plugin's own code: its last failed run ({entry, at_ms, message}) until a run of it succeeds, so it can say in its panel what went wrong last time (a memory or time limit, a refused permission); null when there is none, and outside a plugin run. Needs no command group
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "plugin.last_failure",
  "label": "Plugin Last Failure",
  "panel": "",
  "params": "No parameters. For a plugin's own code: its last failed run ({entry, at_ms, message}) until a run of it succeeds, so it can say in its panel what went wrong last time (a memory or time limit, a refused permission); null when there is none, and outside a plugin run. Needs no command group",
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
