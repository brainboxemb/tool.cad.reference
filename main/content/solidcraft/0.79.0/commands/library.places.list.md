{
  "referenceBackend": "solidcraft",
  "referenceCategory": "library",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "library.places.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/library.places.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/library.places.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/library.places.list.json)

## Input JSON Schema

List the library places: the built-in library, My Library and the user's places, in the order their libraries are used. Reads no files: it answers from what the session holds.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the library places: the built-in library, My Library and the user's places, in the\norder their libraries are used. Reads no files: it answers from what the session holds.",
  "title": "LibraryPlacesListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`library.places.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` places ` | ` array ` of ([` ListedPlace `](#output-json-schema-type-listedplace)) | Yes | Every place, in the order libraries are used: the built-in library first. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` places `

- ` Array item ` — [` ListedPlace `](#output-json-schema-type-listedplace)

### Referenced types

#### Output JSON Schema type ListedLibrary

` object `

One library of a place.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` available ` | ` boolean ` | Yes | Whether its entries are used. |  |
| ` entries ` | ` integer ` | Yes | Entries listed, refused ones included. | minimum: ` 0 `; format: ` "uint" ` |
| ` folder ` | ` string \| null ` | Yes | Its own folder; none for the built-in library. |  |
| ` id ` | ` string \| null ` | Yes |  |  |
| ` name ` | ` string \| null ` | Yes |  |  |
| ` refused ` | ` integer ` | Yes | Entries listed but refused, each for its own reason. | minimum: ` 0 `; format: ` "uint" ` |
| ` why ` | ` string \| null ` | Yes | Why it isn't used, or why it can't be changed. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ListedPlace

` object `

One place as the session holds it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` string ` | Yes | \`built\_in\`, \`library\` (one library folder) or \`folder\` (a folder of library folders). |  |
| ` libraries ` | ` array ` of ([` ListedLibrary `](#output-json-schema-type-listedlibrary)) | Yes | Its libraries as the scan found them, each with its status among all places. |  |
| ` my_library ` | ` boolean ` | Yes | Whether it is My Library, where new libraries are saved. |  |
| ` path ` | ` string \| null ` | Yes | Its folder; none for the built-in library. |  |
| ` read_only ` | ` boolean ` | Yes | Whether SolidCraft may not change the libraries there. |  |
| ` scan ` | ` string ` | Yes | How far its scan has got: \`scanned\`, \`scanning\` or \`not\_scanned\`. |  |
| ` why ` | ` string \| null ` | Yes | Why the place can't be read, or why its scan couldn't start. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ListedLibrary": {
      "description": "One library of a place.",
      "properties": {
        "available": {
          "description": "Whether its entries are used.",
          "type": "boolean"
        },
        "entries": {
          "description": "Entries listed, refused ones included.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "folder": {
          "description": "Its own folder; none for the built-in library.",
          "type": [
            "string",
            "null"
          ]
        },
        "id": {
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "type": [
            "string",
            "null"
          ]
        },
        "refused": {
          "description": "Entries listed but refused, each for its own reason.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "why": {
          "description": "Why it isn't used, or why it can't be changed.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "folder",
        "available",
        "why",
        "entries",
        "refused"
      ],
      "type": "object"
    },
    "ListedPlace": {
      "description": "One place as the session holds it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "`built_in`, `library` (one library folder) or `folder` (a folder of library folders).",
          "type": "string"
        },
        "libraries": {
          "description": "Its libraries as the scan found them, each with its status among all places.",
          "items": {
            "$ref": "#/$defs/ListedLibrary"
          },
          "type": "array"
        },
        "my_library": {
          "description": "Whether it is My Library, where new libraries are saved.",
          "type": "boolean"
        },
        "path": {
          "description": "Its folder; none for the built-in library.",
          "type": [
            "string",
            "null"
          ]
        },
        "read_only": {
          "description": "Whether SolidCraft may not change the libraries there.",
          "type": "boolean"
        },
        "scan": {
          "description": "How far its scan has got: `scanned`, `scanning` or `not_scanned`.",
          "type": "string"
        },
        "why": {
          "description": "Why the place can't be read, or why its scan couldn't start.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "kind",
        "path",
        "read_only",
        "my_library",
        "scan",
        "why",
        "libraries"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `library.places.list` returns.",
  "properties": {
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
    "places": {
      "description": "Every place, in the order libraries are used: the built-in library first.",
      "items": {
        "$ref": "#/$defs/ListedPlace"
      },
      "type": "array"
    }
  },
  "required": [
    "places"
  ],
  "title": "LibraryPlacesListed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ places: [{kind, path, read_only, my_library, scan, why, libraries}], the built-in library first; reads no files
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "library.places.list",
  "label": "List Library Places",
  "panel": "",
  "params": "→ places: [{kind, path, read_only, my_library, scan, why, libraries}], the built-in library first; reads no files",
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
