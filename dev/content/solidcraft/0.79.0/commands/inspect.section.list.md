{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.section.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.section.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.section.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.section.list.json)

## Input JSON Schema

\`inspect.section.list\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`inspect.section.list` takes no parameters.",
  "title": "SectionListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.section.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sections ` | ` array ` of ([` SectionEntry `](#output-json-schema-type-sectionentry)) | Yes | The design's saved sections, in the order they were made. |  |
| ` shown ` | ` string \| null ` | Yes | The saved section the planes on show are exactly those of, if any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sections `

- ` Array item ` — [` SectionEntry `](#output-json-schema-type-sectionentry)

### Referenced types

#### Output JSON Schema type SectionBox

` object `

A box a section cuts to, in the world (mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes | Its highest corner. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes | Its lowest corner. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` size ` | ` array ` of (` number `) | Yes | Its size along X, Y and Z. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` around ` | ` array ` of (` string `) | No | The bodies it was put around, when \`around\` named some. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | Why nothing shows, when no visible body reaches into the box. |  |


#### Output JSON Schema type SectionEntry

` object `

One saved section, as \`inspect.section.list\` gives it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hatch ` | ` boolean ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` planes ` | ` array ` of ([` SectionPlaneState `](#output-json-schema-type-sectionplanestate)) | Yes |  |  |
| ` box ` | [` SectionBox `](#output-json-schema-type-sectionbox) \| ` null ` | No | The box it cuts to, when its planes are the three slices of one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SectionPlaneState

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hidden ` | ` boolean ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` normal ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reference ` | ` string \| null ` | No |  |  |
| ` slice ` | ` number \| null ` | No | A slice's thickness. | format: ` "double" ` |
| ` stale ` | ` boolean \| null ` | No | Attached planes always report whether this is only their last known location. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SectionBox": {
      "description": "A box a section cuts to, in the world (mm).",
      "properties": {
        "around": {
          "description": "The bodies it was put around, when `around` named some.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "description": "Its highest corner.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
          "description": "Its lowest corner.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "note": {
          "description": "Why nothing shows, when no visible body reaches into the box.",
          "type": [
            "string",
            "null"
          ]
        },
        "size": {
          "description": "Its size along X, Y and Z.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "min",
        "max",
        "size"
      ],
      "type": "object"
    },
    "SectionEntry": {
      "description": "One saved section, as `inspect.section.list` gives it.",
      "properties": {
        "box": {
          "anyOf": [
            {
              "$ref": "#/$defs/SectionBox"
            },
            {
              "type": "null"
            }
          ],
          "description": "The box it cuts to, when its planes are the three slices of one."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hatch": {
          "type": "boolean"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "planes": {
          "items": {
            "$ref": "#/$defs/SectionPlaneState"
          },
          "type": "array"
        }
      },
      "required": [
        "id",
        "name",
        "planes",
        "hatch"
      ],
      "type": "object"
    },
    "SectionPlaneState": {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hidden": {
          "type": "boolean"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "normal": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "origin": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "reference": {
          "type": [
            "string",
            "null"
          ]
        },
        "slice": {
          "description": "A slice's thickness.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "stale": {
          "description": "Attached planes always report whether this is only their last known location.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "origin",
        "normal",
        "hidden"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.section.list` returns.",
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
    "sections": {
      "description": "The design's saved sections, in the order they were made.",
      "items": {
        "$ref": "#/$defs/SectionEntry"
      },
      "type": "array"
    },
    "shown": {
      "description": "The saved section the planes on show are exactly those of, if any.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "sections",
    "shown"
  ],
  "title": "SectionListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → sections: [{name, planes: [{id, origin, normal, hidden, slice?}], box?: {min, max, size}, hatch}], the saved sections in the order they were made; shown: the name of the saved section that is on show exactly as saved (its planes shown and hidden, their slices and its hatch), or null, which it is also while the Analysis folder is hidden
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "inspect.section.list",
  "label": "List Saved Section Analyses",
  "panel": "",
  "params": "no parameters → sections: [{name, planes: [{id, origin, normal, hidden, slice?}], box?: {min, max, size}, hatch}], the saved sections in the order they were made; shown: the name of the saved section that is on show exactly as saved (its planes shown and hidden, their slices and its hatch), or null, which it is also while the Analysis folder is hidden",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
