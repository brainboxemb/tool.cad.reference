{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.section.show",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.section.show.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.section.show.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.section.show.json)

## Input JSON Schema

Show a saved section (\`inspect.section.show\`): in place of the one on show, or with \`add\` beside the planes on show.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` section ` | ` string ` | Yes | The saved section, by name. |  |
| ` add ` | ` boolean \| null ` | No | Add instead of replacing. Coincident fixed cuts share a slot. An attached cut shares a slot only with the same saved plane, since different supports can move apart. Each distinct cut counts towards the limit, even when the planes coincide. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show a saved section (`inspect.section.show`): in place of the one on show, or with `add`\nbeside the planes on show.",
  "properties": {
    "add": {
      "description": "Add instead of replacing. Coincident fixed cuts share a slot. An attached cut shares\na slot only with the same saved plane, since different supports can move apart.\nEach distinct cut counts towards the limit, even when the planes coincide.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "section": {
      "description": "The saved section, by name.",
      "type": "string"
    }
  },
  "required": [
    "section"
  ],
  "title": "SectionShowParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.section.show\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hatch ` | ` boolean ` | Yes | Whether the cut faces are hatched. |  |
| ` planes ` | ` array ` of ([` SectionPlaneState `](#output-json-schema-type-sectionplanestate)) | Yes | Every plane of the section by id, hidden ones included. |  |
| ` section ` | ` string ` | Yes | The saved section now on show. |  |
| ` box ` | [` SectionBox `](#output-json-schema-type-sectionbox) \| ` null ` | No | The box the section cuts to, when its planes are the three slices of one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` box `

- ` anyOf 1 ` — [` SectionBox `](#output-json-schema-type-sectionbox)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` planes `

- ` Array item ` — [` SectionPlaneState `](#output-json-schema-type-sectionplanestate)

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
  "description": "What `inspect.section.show` returns.",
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
      "description": "The box the section cuts to, when its planes are the three slices of one."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hatch": {
      "description": "Whether the cut faces are hatched.",
      "type": "boolean"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "planes": {
      "description": "Every plane of the section by id, hidden ones included.",
      "items": {
        "$ref": "#/$defs/SectionPlaneState"
      },
      "type": "array"
    },
    "section": {
      "description": "The saved section now on show.",
      "type": "string"
    }
  },
  "required": [
    "section",
    "planes",
    "hatch"
  ],
  "title": "SectionShown",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
section: a saved section's name; it replaces the section on show, so the planes follow it; add?: bool, add its planes to the section on show instead (coincident fixed planes share a slot; attached planes share only with the same saved source; at most 6 planes). One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "section",
  "id": "inspect.section.show",
  "label": "Show Saved Section Analysis",
  "panel": "",
  "params": "section: a saved section's name; it replaces the section on show, so the planes follow it; add?: bool, add its planes to the section on show instead (coincident fixed planes share a slot; attached planes share only with the same saved source; at most 6 planes). One undo step",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified, output: modified |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
