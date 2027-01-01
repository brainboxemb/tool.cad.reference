{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.places.set",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.places.set.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.places.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.places.set.json)

## Input JSON Schema

Change a library place: whether it is read-only, and where it is in the list.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The place's folder, as listed. |  |
| ` at ` | ` integer \| null ` | No | Where in the list it moves to, from 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` read_only ` | ` boolean \| null ` | No |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a library place: whether it is read-only, and where it is in the list.",
  "properties": {
    "at": {
      "description": "Where in the list it moves to, from 0.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "path": {
      "description": "The place's folder, as listed.",
      "type": "string"
    },
    "read_only": {
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "path"
  ],
  "title": "LibraryPlacesSetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.places.add\`, \`.remove\` and \`.set\` return: the change as checked, for the app to apply to its list.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The place's folder. |  |
| ` at ` | ` integer \| null ` | No | Where in the list the place is after the change, when it says. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` kind ` | ` string \| null ` | No | \`library\` or \`folder\`, for an added place. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` read_only ` | ` boolean \| null ` | No | Whether the place is read-only after the change, when it says. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.places.add`, `.remove` and `.set` return: the change as checked, for the app\nto apply to its list.",
  "properties": {
    "at": {
      "description": "Where in the list the place is after the change, when it says.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kind": {
      "description": "`library` or `folder`, for an added place.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The place's folder.",
      "type": "string"
    },
    "read_only": {
      "description": "Whether the place is read-only after the change, when it says.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "path"
  ],
  "title": "LibraryPlaceChange",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: a listed place, read_only?, at?: its new position; the app changes it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "library.places.set",
  "label": "Change Library Place",
  "panel": "",
  "params": "path: a listed place, read_only?, at?: its new position; the app changes it",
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
