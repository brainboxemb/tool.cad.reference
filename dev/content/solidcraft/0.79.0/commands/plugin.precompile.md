{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "plugin.precompile",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/plugin.precompile.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/plugin.precompile.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/plugin.precompile.json)

Precompile Plugin

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plugin ` | ` string ` | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "plugin": {
      "type": "string"
    }
  },
  "required": [
    "plugin"
  ],
  "title": "PrecompileParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cached ` | [` CacheStatus `](#output-json-schema-type-cachestatus) | Yes |  |  |
| ` plugin ` | ` string ` | Yes |  |  |
| ` seconds ` | ` number ` | Yes |  | format: ` "double" ` |
| ` version ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Referenced types

#### Output JSON Schema type CacheStatus

` string `

enum: ` ["already", "written"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CacheStatus": {
      "enum": [
        "already",
        "written"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "cached": {
      "$ref": "#/$defs/CacheStatus"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "plugin": {
      "type": "string"
    },
    "seconds": {
      "format": "double",
      "type": "number"
    },
    "version": {
      "type": "string"
    }
  },
  "required": [
    "plugin",
    "version",
    "cached",
    "seconds"
  ],
  "title": "PrecompileResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plugin: name or id of an installed plugin; synchronously compile into the plugin cache without executing guest code
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "plugin.precompile",
  "label": "Precompile Plugin",
  "panel": "",
  "params": "plugin: name or id of an installed plugin; synchronously compile into the plugin cache without executing guest code",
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
