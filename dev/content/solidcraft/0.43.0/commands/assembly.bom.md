{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "assembly.bom",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/assembly.bom.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/assembly.bom.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/assembly.bom.json)

## Input JSON Schema

The bill of materials below a component: its parts, counted through subassemblies, by part number. Each component's bom type counts: a phantom has no row (what it holds counts where it is placed), a reference counts nowhere, and a purchased or inseparable component is one row.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` number \| string \| null ` | No | The component, by id or name (default: the design). | default: ` null ` |
| ` format ` | ` string \| null ` | No | With \`path\`: \`csv\` or \`json\`, in any case (default: from the path's extension). | default: ` null ` |
| ` group_by ` | ` enum ` \| ` array ` of (` enum `) \| ` null ` | No |  |  |
| ` group_children ` | ` boolean \| null ` | No | A component with a part number is one row, the parts placed inside it listed under it as \`children\` rather than as rows of their own (default false). | default: ` null ` |
| ` levels ` | ` enum ` | No | \`flat\` (the default): every part at any depth, counted through its subassemblies; \`top\`: the component's direct children, subassemblies as one row each. | default: ` null `; enum: ` ["flat", "top", null] ` |
| ` path ` | ` string \| null ` | No | Also write the bill of materials to this \`.csv\` or \`.json\` file (children as items 1.1, 1.2…). | default: ` null ` |


### Structure: ` group_by `

- ` anyOf 1 ` — ` enum ` \| ` array ` of (` enum `): What makes two components one row: part\_number (the default; components without a part number get a row per definition) or definition, as a word or a one-item list.
    - ` anyOf 1 ` — ` enum `: enum: ` ["part_number", "definition"] `
    - ` anyOf 2 ` — ` array ` of (` enum `): minItems: ` 1 `; maxItems: ` 1 `
        - ` Array item ` — ` enum `: enum: ` ["part_number", "definition"] `
- ` anyOf 2 ` — ` null `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The bill of materials below a component: its parts, counted through subassemblies, by part\nnumber. Each component's bom type counts: a phantom has no row (what it holds counts where it\nis placed), a reference counts nowhere, and a purchased or inseparable component is one row.",
  "properties": {
    "component": {
      "default": null,
      "description": "The component, by id or name (default: the design).",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "format": {
      "default": null,
      "description": "With `path`: `csv` or `json`, in any case (default: from the path's extension).",
      "type": [
        "string",
        "null"
      ]
    },
    "group_by": {
      "anyOf": [
        {
          "anyOf": [
            {
              "enum": [
                "part_number",
                "definition"
              ]
            },
            {
              "items": {
                "enum": [
                  "part_number",
                  "definition"
                ]
              },
              "maxItems": 1,
              "minItems": 1,
              "type": "array"
            }
          ],
          "description": "What makes two components one row: part_number (the default; components without a part number get a row per definition) or definition, as a word or a one-item list."
        },
        {
          "type": "null"
        }
      ]
    },
    "group_children": {
      "default": null,
      "description": "A component with a part number is one row, the parts placed inside it listed under it as\n`children` rather than as rows of their own (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "levels": {
      "default": null,
      "description": "`flat` (the default): every part at any depth, counted through its subassemblies; `top`:\nthe component's direct children, subassemblies as one row each.",
      "enum": [
        "flat",
        "top",
        null
      ]
    },
    "path": {
      "default": null,
      "description": "Also write the bill of materials to this `.csv` or `.json` file (children as items 1.1,\n1.2…).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "BomParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assembly.bom\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component listed, by id (0: the design). | minimum: ` 0 `; format: ` "uint64" ` |
| ` group_by ` | ` array ` of (` string `) | Yes | \`\["part\_number"\]\` or \`\["definition"\]\`. |  |
| ` group_children ` | ` boolean ` | Yes |  |  |
| ` levels ` | ` string ` | Yes | \`flat\` or \`top\`. |  |
| ` rows ` | ` array ` of ([` BomRow `](#output-json-schema-type-bomrow)) | Yes | The rows, by part number; rows without one after them, by name. |  |
| ` total_occurrences ` | ` integer ` | Yes | How many occurrences the rows count, children included. | minimum: ` 0 `; format: ` "uint64" ` |
| ` format ` | ` string \| null ` | No | With \`path\`: \`csv\` or \`json\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` path ` | ` string \| null ` | No | With \`path\`: the file written. |  |


### Structure: ` group_by `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` rows `

- ` Array item ` — [` BomRow `](#output-json-schema-type-bomrow)

### Referenced types

#### Output JSON Schema type BomChild

` object `

A part placed inside a row's component, with \`group\_children\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bom_type ` | ` string ` | Yes |  |  |
| ` count ` | ` integer ` | Yes | How many in all. | minimum: ` 0 `; format: ` "uint64" ` |
| ` definition ` | ` string ` | Yes |  |  |
| ` description ` | ` string ` | Yes |  |  |
| ` each ` | ` integer ` | Yes | How many are in one of the row's component. | minimum: ` 0 `; format: ` "uint64" ` |
| ` item ` | ` string ` | Yes | Its number under its row, such as \`2.1\`. |  |
| ` part_number ` | ` string ` | Yes |  |  |
| ` revision ` | ` string ` | Yes |  |  |


#### Output JSON Schema type BomRow

` object `

One row of a bill of materials.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bom_type ` | ` string ` | Yes | \`normal\`, \`purchased\` or \`inseparable\`. |  |
| ` components ` | ` array ` of (` integer `) | Yes | The components' ids. |  |
| ` count ` | ` integer ` | Yes | How many are placed. | minimum: ` 0 `; format: ` "uint64" ` |
| ` definition ` | ` string ` | Yes | The components' names, \`; \` between them. |  |
| ` description ` | ` string ` | Yes |  |  |
| ` item ` | ` integer ` | Yes | Its number, from 1. | minimum: ` 0 `; format: ` "uint" ` |
| ` part_number ` | ` string ` | Yes |  |  |
| ` properties ` | ` object ` | Yes | Their free properties, by name. |  |
| ` revision ` | ` string ` | Yes |  |  |
| ` children ` | ` array \| null ` | No | With \`group\_children\`: the parts placed inside it. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BomChild": {
      "description": "A part placed inside a row's component, with `group_children`.",
      "properties": {
        "bom_type": {
          "type": "string"
        },
        "count": {
          "description": "How many in all.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "definition": {
          "type": "string"
        },
        "description": {
          "type": "string"
        },
        "each": {
          "description": "How many are in one of the row's component.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "item": {
          "description": "Its number under its row, such as `2.1`.",
          "type": "string"
        },
        "part_number": {
          "type": "string"
        },
        "revision": {
          "type": "string"
        }
      },
      "required": [
        "item",
        "part_number",
        "description",
        "revision",
        "bom_type",
        "each",
        "count",
        "definition"
      ],
      "type": "object"
    },
    "BomRow": {
      "description": "One row of a bill of materials.",
      "properties": {
        "bom_type": {
          "description": "`normal`, `purchased` or `inseparable`.",
          "type": "string"
        },
        "children": {
          "description": "With `group_children`: the parts placed inside it.",
          "items": {
            "$ref": "#/$defs/BomChild"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "components": {
          "description": "The components' ids.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "count": {
          "description": "How many are placed.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "definition": {
          "description": "The components' names, `; ` between them.",
          "type": "string"
        },
        "description": {
          "type": "string"
        },
        "item": {
          "description": "Its number, from 1.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "part_number": {
          "type": "string"
        },
        "properties": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "Their free properties, by name.",
          "type": "object"
        },
        "revision": {
          "type": "string"
        }
      },
      "required": [
        "item",
        "part_number",
        "description",
        "revision",
        "bom_type",
        "count",
        "definition",
        "components",
        "properties"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `assembly.bom` returns.",
  "properties": {
    "component": {
      "description": "The component listed, by id (0: the design).",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "format": {
      "description": "With `path`: `csv` or `json`.",
      "type": [
        "string",
        "null"
      ]
    },
    "group_by": {
      "description": "`[\"part_number\"]` or `[\"definition\"]`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "group_children": {
      "type": "boolean"
    },
    "levels": {
      "description": "`flat` or `top`.",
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
      "description": "With `path`: the file written.",
      "type": [
        "string",
        "null"
      ]
    },
    "rows": {
      "description": "The rows, by part number; rows without one after them, by name.",
      "items": {
        "$ref": "#/$defs/BomRow"
      },
      "type": "array"
    },
    "total_occurrences": {
      "description": "How many occurrences the rows count, children included.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "component",
    "levels",
    "group_by",
    "group_children",
    "rows",
    "total_occurrences"
  ],
  "title": "Bom",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id or name (default the design); levels?: flat (default: every part at any depth, counted through its subassemblies) | top (the component's direct children, subassemblies as one row each); group_by?: ["part_number"] (default; components without a part number get a row per definition) | ["definition"]; group_children?: true (a component with a part number is one row, the parts placed inside it listed under it as children: [{item, part_number, description, revision, each, count, definition}], not as rows of their own); path?: write a .csv or .json file (children as items 1.1, 1.2…); format?: csv|json (default from the path). Each component's bom_type counts: phantom has no row (what it holds counts here), reference counts nowhere, purchased and inseparable are one row (in flat, an inseparable one's purchased parts are listed too, under it with group_children and a part number) → rows: [{item, part_number, description, revision, bom_type, count, definition, components, properties, children?}] sorted by part number, total_occurrences (children included)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bom",
  "id": "assembly.bom",
  "label": "Bill of Materials",
  "panel": "INSPECT",
  "params": "component?: id or name (default the design); levels?: flat (default: every part at any depth, counted through its subassemblies) | top (the component's direct children, subassemblies as one row each); group_by?: [\"part_number\"] (default; components without a part number get a row per definition) | [\"definition\"]; group_children?: true (a component with a part number is one row, the parts placed inside it listed under it as children: [{item, part_number, description, revision, each, count, definition}], not as rows of their own); path?: write a .csv or .json file (children as items 1.1, 1.2…); format?: csv|json (default from the path). Each component's bom_type counts: phantom has no row (what it holds counts here), reference counts nowhere, purchased and inseparable are one row (in flat, an inseparable one's purchased parts are listed too, under it with group_children and a part number) → rows: [{item, part_number, description, revision, bom_type, count, definition, components, properties, children?}] sorted by part number, total_occurrences (children included)",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/assembly.bom.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/assembly.bom.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/assembly.bom.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/assembly.bom.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/assembly.bom.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/assembly.bom.md) | metadata changed | unchanged |
| [0.50.0](../../0.50.0/commands/assembly.bom.md) | metadata changed | output: modified |
| [0.49.0](../../0.49.0/commands/assembly.bom.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/assembly.bom.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/assembly.bom.md) | metadata changed | input: modified, output: modified |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/assembly.bom.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
