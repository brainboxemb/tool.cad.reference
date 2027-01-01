{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parts",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parts.library",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parts.library.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parts.library.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parts.library.json)

## Input JSON Schema

List the standard part families, or one family's sizes with their dimensions (mm).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` family ` | ` string \| null ` | No | One family, as the list names it (default: every family). | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the standard part families, or one family's sizes with their dimensions (mm).",
  "properties": {
    "family": {
      "default": null,
      "description": "One family, as the list names it (default: every family).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "PartsLibraryParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parts.library\` returns: every family, or the one asked for.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` families ` | ` array \| null ` | No | Without \`family\`: every family. |  |
| ` family ` | ` string ` | No | Its id, as \`parts.insert\` takes it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` lengths ` | ` array \| null ` | No | The standard lengths (mm), for the families that have one; else \`null\`. |  |
| ` materials ` | ` array \| null ` | No | The materials its parts are made in, the first its default, as \`grade\` takes them; left out for a family with none, such as a bearing, which is bought as a unit, or an inch socket screw. |  |
| ` name ` | ` string ` | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` sizes ` | ` array ` of (` object `) | No | Each size with its dimensions in mm (which depend on the family), \`default\_length\` where the part has a length, and \`fine\_pitches\` (mm) where its standard also has the size with a fine pitch: \`M10x1\` is such a size. |  |
| ` standard ` | ` string ` | No | The standard its sizes follow. |  |
| ` system ` | ` string ` | No | \`metric\` or \`inch\`. |  |
| ` threads ` | ` array \| null ` | No | For a family with a metric thread, the ways it can be made, as \`thread\` takes them (\`cosmetic\`, \`modeled\`); left out for the others. |  |


### Structure: ` families `

- ` Array item ` — [` PartFamily `](#output-json-schema-type-partfamily)

### Structure: ` lengths `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` materials `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sizes `

- ` Array item ` — ` object `
    - ` size ` — ` string ` (required in this object)

### Structure: ` threads `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type PartFamily

` object `

A standard part family.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` family ` | ` string ` | Yes | Its id, as \`parts.insert\` takes it. |  |
| ` lengths ` | ` array \| null ` | Yes | The standard lengths (mm), for the families that have one; else \`null\`. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` sizes ` | ` array ` of (` object `) | Yes | Each size with its dimensions in mm (which depend on the family), \`default\_length\` where the part has a length, and \`fine\_pitches\` (mm) where its standard also has the size with a fine pitch: \`M10x1\` is such a size. |  |
| ` standard ` | ` string ` | Yes | The standard its sizes follow. |  |
| ` system ` | ` string ` | Yes | \`metric\` or \`inch\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` materials ` | ` array \| null ` | No | The materials its parts are made in, the first its default, as \`grade\` takes them; left out for a family with none, such as a bearing, which is bought as a unit, or an inch socket screw. |  |
| ` threads ` | ` array \| null ` | No | For a family with a metric thread, the ways it can be made, as \`thread\` takes them (\`cosmetic\`, \`modeled\`); left out for the others. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PartFamily": {
      "description": "A standard part family.",
      "properties": {
        "family": {
          "description": "Its id, as `parts.insert` takes it.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "lengths": {
          "description": "The standard lengths (mm), for the families that have one; else `null`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "materials": {
          "description": "The materials its parts are made in, the first its default, as `grade` takes them; left out\nfor a family with none, such as a bearing, which is bought as a unit, or an inch socket screw.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "sizes": {
          "description": "Each size with its dimensions in mm (which depend on the family), `default_length`\nwhere the part has a length, and `fine_pitches` (mm) where its standard also has the size\nwith a fine pitch: `M10x1` is such a size.",
          "items": {
            "properties": {
              "size": {
                "type": "string"
              }
            },
            "required": [
              "size"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "standard": {
          "description": "The standard its sizes follow.",
          "type": "string"
        },
        "system": {
          "description": "`metric` or `inch`.",
          "type": "string"
        },
        "threads": {
          "description": "For a family with a metric thread, the ways it can be made, as `thread` takes them\n(`cosmetic`, `modeled`); left out for the others.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "family",
        "name",
        "standard",
        "system",
        "sizes",
        "lengths"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parts.library` returns: every family, or the one asked for.",
  "properties": {
    "families": {
      "description": "Without `family`: every family.",
      "items": {
        "$ref": "#/$defs/PartFamily"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "family": {
      "description": "Its id, as `parts.insert` takes it.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lengths": {
      "description": "The standard lengths (mm), for the families that have one; else `null`.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "materials": {
      "description": "The materials its parts are made in, the first its default, as `grade` takes them; left out\nfor a family with none, such as a bearing, which is bought as a unit, or an inch socket screw.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sizes": {
      "description": "Each size with its dimensions in mm (which depend on the family), `default_length`\nwhere the part has a length, and `fine_pitches` (mm) where its standard also has the size\nwith a fine pitch: `M10x1` is such a size.",
      "items": {
        "properties": {
          "size": {
            "type": "string"
          }
        },
        "required": [
          "size"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "standard": {
      "description": "The standard its sizes follow.",
      "type": "string"
    },
    "system": {
      "description": "`metric` or `inch`.",
      "type": "string"
    },
    "threads": {
      "description": "For a family with a metric thread, the ways it can be made, as `thread` takes them\n(`cosmetic`, `modeled`); left out for the others.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "PartsLibrary",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
family? → families (name, standard, system: metric|inch, sizes, lengths) and, with family, each size's dimensions (mm); fine_pitches: the pitches a size also comes in, written into size (M10x1)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "library",
  "id": "parts.library",
  "label": "Standard Parts",
  "panel": "",
  "params": "family? → families (name, standard, system: metric|inch, sizes, lengths) and, with family, each size's dimensions (mm); fine_pitches: the pitches a size also comes in, written into size (M10x1)",
  "ribbon": [
    {
      "group": "Components",
      "in_menu": false,
      "label": "Parts",
      "tab": "Assemble"
    },
    {
      "group": "Library",
      "in_menu": false,
      "label": "Parts",
      "tab": "Insert"
    }
  ],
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
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
