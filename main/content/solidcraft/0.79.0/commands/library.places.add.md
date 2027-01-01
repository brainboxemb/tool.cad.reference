{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.places.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.places.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.places.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.places.add.json)

## Input JSON Schema

Add a library place. The app keeps the list: the engine checks the change and echoes it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` string ` | Yes | \`library\`: the folder is one library folder. \`folder\`: its subfolders are library folders. | enum: ` ["library", "folder"] ` |
| ` path ` | ` string ` | Yes | The place's folder: an absolute path, at most 4096 bytes. |  |
| ` at ` | ` integer \| null ` | No | Where in the list it goes, from 0. Default: the end. | minimum: ` 0 `; format: ` "uint" ` |
| ` read_only ` | ` boolean \| null ` | No | Whether SolidCraft may not change the libraries there. Default: a network folder is read-only, any other is not. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add a library place. The app keeps the list: the engine checks the change and echoes it.",
  "properties": {
    "at": {
      "description": "Where in the list it goes, from 0. Default: the end.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "kind": {
      "description": "`library`: the folder is one library folder. `folder`: its subfolders are library folders.",
      "enum": [
        "library",
        "folder"
      ],
      "type": "string"
    },
    "path": {
      "description": "The place's folder: an absolute path, at most 4096 bytes.",
      "type": "string"
    },
    "read_only": {
      "description": "Whether SolidCraft may not change the libraries there. Default: a network folder is\nread-only, any other is not.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "path",
    "kind"
  ],
  "title": "LibraryPlacesAddParams",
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
path: absolute folder, kind: library | folder, read_only? (default: true for a network folder), at? (default: the end); the app adds it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "plus",
  "id": "library.places.add",
  "label": "Add Library Place",
  "panel": "",
  "params": "path: absolute folder, kind: library | folder, read_only? (default: true for a network folder), at? (default: the end); the app adds it",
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
