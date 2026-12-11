{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "inspect.section.show",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/inspect.section.show.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/inspect.section.show.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/inspect.section.show.json)

## Input JSON Schema

Show a saved section in place of the one on show (\`inspect.section.show\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` section ` | ` string ` | Yes | The saved section, by name. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show a saved section in place of the one on show (`inspect.section.show`).",
  "properties": {
    "section": {
      "description": "The saved section, by name.",
      "type": "string"
    }
  },
  "required": [
    "section"
  ],
  "title": "SectionNamedParams",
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
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` planes `

- ` Array item ` — [` SectionPlaneState `](#output-json-schema-type-sectionplanestate)

### Referenced types

#### Output JSON Schema type SectionPlaneState

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hidden ` | ` boolean ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` normal ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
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
section: a saved section's name; it replaces the section on show, so the planes follow it. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "section",
  "id": "inspect.section.show",
  "label": "Show Saved Section Analysis",
  "panel": "",
  "params": "section: a saved section's name; it replaces the section on show, so the planes follow it. One undo step",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/inspect.section.show.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/inspect.section.show.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.section.show.md) | metadata changed | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/inspect.section.show.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.section.show.md) | unchanged | unchanged |
| 0.52.0 (current) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.section.show.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
