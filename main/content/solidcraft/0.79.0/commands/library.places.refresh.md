{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.places.refresh",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.places.refresh.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.places.refresh.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.places.refresh.json)

## Input JSON Schema

Scan library places again: one place, or every place.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed_only ` | ` boolean ` | No | Scan only the places whose files changed since their last scan, judged by each file's length and time (opening the window, and its focus). Default: scan in full (the Refresh button), which also reads an edit that kept a file's length and time. | default: ` false ` |
| ` path ` | ` string \| null ` | No | The place's folder, as listed. Default: every place. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Scan library places again: one place, or every place.",
  "properties": {
    "changed_only": {
      "default": false,
      "description": "Scan only the places whose files changed since their last scan, judged by each file's\nlength and time (opening the window, and its focus). Default: scan in full (the Refresh\nbutton), which also reads an edit that kept a file's length and time.",
      "type": "boolean"
    },
    "path": {
      "description": "The place's folder, as listed. Default: every place.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "LibraryPlacesRefreshParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.places.refresh\` returns: which places the app scans again.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string \| null ` | Yes | The place's folder; none for every place. |  |
| ` changed_only ` | ` boolean ` | No | Only the places whose files changed. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.places.refresh` returns: which places the app scans again.",
  "properties": {
    "changed_only": {
      "description": "Only the places whose files changed.",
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
    },
    "path": {
      "description": "The place's folder; none for every place.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "path"
  ],
  "title": "LibraryPlacesRefreshed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path?: a listed place (default: every place); changed_only? false: only places whose files changed, by each file's length and time; the app scans it again
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "refresh",
  "id": "library.places.refresh",
  "label": "Rescan Library Places",
  "panel": "",
  "params": "path?: a listed place (default: every place); changed_only? false: only places whose files changed, by each file's length and time; the app scans it again",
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
