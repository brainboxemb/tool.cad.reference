{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "plugin.preview",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/plugin.preview.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/plugin.preview.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/plugin.preview.json)

## Input JSON Schema

Ask whether the plugin run under way is a live preview (\`plugin.preview\`).


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Ask whether the plugin run under way is a live preview (`plugin.preview`).",
  "title": "PreviewParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` preview ` | ` boolean ` | Yes | True while a plugin dialog's live preview runs the entry on a scratch design that is thrown away; false in a run whose result is kept. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "preview": {
      "description": "True while a plugin dialog's live preview runs the entry on a scratch design that is\nthrown away; false in a run whose result is kept.",
      "type": "boolean"
    }
  },
  "required": [
    "preview"
  ],
  "title": "PreviewResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
No parameters. For a plugin's own code: preview is true while a plugin dialog's live preview runs the entry on a scratch design that is thrown away, so the entry can leave out detail the preview does not need (small holes, fastener models); false in a run whose result is kept. Needs no command group
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "plugin.preview",
  "label": "Plugin Preview",
  "panel": "",
  "params": "No parameters. For a plugin's own code: preview is true while a plugin dialog's live preview runs the entry on a scratch design that is thrown away, so the entry can leave out detail the preview does not need (small holes, fastener models); false in a run whose result is kept. Needs no command group",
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
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
