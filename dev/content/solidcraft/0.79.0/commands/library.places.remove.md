{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.places.remove",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.places.remove.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.places.remove.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.places.remove.json)

## Input JSON Schema

Remove a library place from the list. Its files are left as they are.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The place's folder, as listed. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove a library place from the list. Its files are left as they are.",
  "properties": {
    "path": {
      "description": "The place's folder, as listed.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "LibraryPlacesRemoveParams",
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
path: a listed place; its files are left as they are; the app removes it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "library.places.remove",
  "label": "Remove Library Place",
  "panel": "",
  "params": "path: a listed place; its files are left as they are; the app removes it",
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
