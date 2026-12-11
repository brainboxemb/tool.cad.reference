{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "component.insert_design",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/component.insert_design.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/component.insert_design.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/component.insert_design.json)

## Input JSON Schema

Insert a design file as a new component linked to it: its solid bodies as placed in that design, and a copy of its design properties. The link remembers the file, so \`component.update\_links\` can read it again. One undo step. With \`reuse\`, a design already linked gets another placement instead of another link.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The design (\`.sc\`) to link, by file path. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` configuration ` | [` RowRef `](#input-json-schema-type-rowref) \| ` null ` | No | Source configuration row, by name or stable id. Omitted or null follows the source's saved state. The link stores the resolved id, so renaming the row keeps the selection. |  |
| ` name ` | ` string \| null ` | No | The component's name. Default: the design's name. | default: ` null ` |
| ` parent ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | The component to put it in, by id or name. Default: the active one. |  |
| ` reuse ` | ` boolean \| null ` | No | Reuse an existing link to the same file and configuration when there is one, placing another occurrence of it. Default: false. | default: ` null ` |
| ` translate ` | [` Translation `](#input-json-schema-type-translation) \| ` null ` | No | Where to place it, in mm from the parent's origin. Default: \[0, 0, 0\], also with \`reuse\`. |  |


### Structure: ` configuration `

- ` anyOf 1 ` — [` RowRef `](#input-json-schema-type-rowref)
- ` anyOf 2 ` — ` null `

### Structure: ` translate `

- ` anyOf 1 ` — [` Translation `](#input-json-schema-type-translation)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type RowRef

` string ` \| ` integer `

A configuration row: its name, or its id as \`config.table\` lists it.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type Translation

` array ` of (` number `) \| ` object `

A distance in mm, as \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "RowRef": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A configuration row: its name, or its id as `config.table` lists it."
    },
    "Translation": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A distance in mm, as [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Insert a design file as a new component linked to it: its solid bodies as placed in that\ndesign, and a copy of its design properties. The link remembers the file, so\n`component.update_links` can read it again. One undo step. With `reuse`, a design already\nlinked gets another placement instead of another link.",
  "properties": {
    "configuration": {
      "anyOf": [
        {
          "$ref": "#/$defs/RowRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "Source configuration row, by name or stable id. Omitted or null follows the source's\nsaved state. The link stores the resolved id, so renaming the row keeps the selection."
    },
    "name": {
      "default": null,
      "description": "The component's name. Default: the design's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "parent": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component to put it in, by id or name. Default: the active one."
    },
    "path": {
      "description": "The design (`.sc`) to link, by file path.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "reuse": {
      "default": null,
      "description": "Reuse an existing link to the same file and configuration when there is one, placing\nanother occurrence of it. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "translate": {
      "anyOf": [
        {
          "$ref": "#/$defs/Translation"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where to place it, in mm from the parent's origin. Default: [0, 0, 0], also with `reuse`."
    }
  },
  "required": [
    "path"
  ],
  "title": "InsertDesignParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.insert\_design\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "With `reuse`, a link to the file existed: only a new placement of its component.",
      "properties": {
        "component": {
          "description": "The linked component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence": {
          "description": "The new placement, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "occurrence",
        "component"
      ],
      "type": "object"
    },
    {
      "description": "A new component, linked to the file.",
      "properties": {
        "bodies": {
          "description": "The bodies the link brought in.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "component": {
          "description": "The new component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "created_bodies": {
          "description": "The same bodies, as the commands that make bodies report them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "feature": {
          "description": "The Import feature that holds the bodies, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "The component's name.",
          "type": "string"
        },
        "occurrence": {
          "description": "Its placement, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "path": {
          "description": "The file as the link stores it (relative to this design's folder when it is saved).",
          "type": "string"
        },
        "warnings": {
          "description": "What the design file gave that did not come in (such as mesh bodies).",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "component",
        "occurrence",
        "name",
        "feature",
        "path",
        "bodies",
        "created_bodies",
        "warnings"
      ],
      "type": "object"
    }
  ],
  "description": "What `component.insert_design` returns.",
  "properties": {
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "InsertDesignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: a .sc design → a new component linked to it, holding its solid bodies as placed in that design and a copy of its design properties; configuration?: a row name or id (null or omitted: the saved source state); name? (default: the design's name); parent?: component id or name (default: the active one); translate?: [x,y,z] in mm from the destination parent's origin (default [0,0,0], also with reuse); reuse?: bool (default false): insert a free occurrence, reusing an existing link to the same file and configuration when available
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "component",
  "id": "component.insert_design",
  "label": "Insert Design",
  "panel": "ASSEMBLE",
  "params": "path: a .sc design → a new component linked to it, holding its solid bodies as placed in that design and a copy of its design properties; configuration?: a row name or id (null or omitted: the saved source state); name? (default: the design's name); parent?: component id or name (default: the active one); translate?: [x,y,z] in mm from the destination parent's origin (default [0,0,0], also with reuse); reuse?: bool (default false): insert a free occurrence, reusing an existing link to the same file and configuration when available",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/component.insert_design.md) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/component.insert_design.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.insert_design.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/component.insert_design.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.insert_design.md) | metadata changed | input: modified, output: modified |
| [0.52.0](../../0.52.0/commands/component.insert_design.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.insert_design.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/component.insert_design.md) | metadata changed | input: modified, output: modified |
| [0.48.1](../../0.48.1/commands/component.insert_design.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/component.insert_design.md) | metadata changed | input: modified |
| 0.43.0 (current) | metadata changed | input: modified |
| [0.42.0](../../0.42.0/commands/component.insert_design.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
