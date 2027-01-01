{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "assembly.bom",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/assembly.bom.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/assembly.bom.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/assembly.bom.json)

## Input JSON Schema

The bill of materials below a component: its parts, counted through subassemblies, by part number. Each placement counts as its occurrence's bom type, else its component's: a phantom has no row (what it holds counts where it is placed), a reference counts nowhere, and a purchased or inseparable component is one row.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` number \| string \| null ` | No | The component, by id or name (default: the design). | default: ` null ` |
| ` format ` | ` string \| null ` | No | With \`path\`: \`csv\` or \`json\`, in any case (default: from the path's extension). | default: ` null ` |
| ` group_by ` | ` enum ` \| ` array ` of (` enum `) \| ` null ` | No |  |  |
| ` group_children ` | ` boolean \| null ` | No | A component with a part number is one row, the parts placed inside it listed under it as \`children\` rather than as rows of their own (default false). | default: ` null ` |
| ` levels ` | ` enum ` | No | \`flat\` (the default): every part at any depth, counted through its subassemblies; \`top\`: the component's direct children, subassemblies as one row each; \`all\`: as top, each subassembly's own rows listed after it, to any depth. | default: ` null `; enum: ` ["flat", "top", "all", null] ` |
| ` mass ` | ` boolean \| null ` | No | Measure each part: \`mass\_g\` on its row, and \`total\_mass\_g\` (default false). | default: ` null ` |
| ` path ` | ` string \| null ` | No | Also write the bill of materials to this \`.csv\` or \`.json\` file (children as items 1.1, 1.2…). | default: ` null ` |
| ` show_purchased_contents ` | ` boolean \| null ` | No | In all levels, a purchased part's contents listed under it too (default false). | default: ` null ` |
| ` show_suppressed_parts ` | ` boolean \| null ` | No | A part a configuration switches off (no bodies, a suppressed feature of its own), or a suppressed linked design with all its parts, listed as placed (default false: it counts nowhere). | default: ` null ` |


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
  "description": "The bill of materials below a component: its parts, counted through subassemblies, by part\nnumber. Each placement counts as its occurrence's bom type, else its component's: a phantom has\nno row (what it holds counts where it is placed), a reference counts nowhere, and a purchased or\ninseparable component is one row.",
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
      "description": "`flat` (the default): every part at any depth, counted through its subassemblies; `top`:\nthe component's direct children, subassemblies as one row each; `all`: as top, each\nsubassembly's own rows listed after it, to any depth.",
      "enum": [
        "flat",
        "top",
        "all",
        null
      ]
    },
    "mass": {
      "default": null,
      "description": "Measure each part: `mass_g` on its row, and `total_mass_g` (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "Also write the bill of materials to this `.csv` or `.json` file (children as items 1.1,\n1.2…).",
      "type": [
        "string",
        "null"
      ]
    },
    "show_purchased_contents": {
      "default": null,
      "description": "In all levels, a purchased part's contents listed under it too (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "show_suppressed_parts": {
      "default": null,
      "description": "A part a configuration switches off (no bodies, a suppressed feature of its own), or a\nsuppressed linked design with all its parts, listed as placed (default false: it counts\nnowhere).",
      "type": [
        "boolean",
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
| ` levels ` | ` string ` | Yes | \`flat\`, \`top\` or \`all\`. |  |
| ` mass ` | ` boolean ` | Yes |  |  |
| ` numbered ` | ` boolean ` | Yes | Whether the view's item numbers are saved. |  |
| ` rows ` | ` array ` of ([` BomRow `](#output-json-schema-type-bomrow)) | Yes | The rows, by part number; rows without one after them, by name. In a numbered view each level goes by item number; in all levels each row is followed by the rows under it. |  |
| ` show_purchased_contents ` | ` boolean ` | Yes |  |  |
| ` show_suppressed_parts ` | ` boolean ` | Yes |  |  |
| ` total_occurrences ` | ` integer ` | Yes | How many occurrences the rows count, children included. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` format ` | ` string \| null ` | No | With \`path\`: \`csv\` or \`json\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` path ` | ` string \| null ` | No | With \`path\`: the file written. |  |
| ` total_mass_g ` | ` number \| null ` | No | With \`mass\`: what the assembly weighs, in grams; null when unknown. | format: ` "double" ` |
| ` warnings ` | ` array ` of (` string `) | No | Older links whose suppressed parts may be counted until Update Links reads the source. |  |


### Structure: ` group_by `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` rows `

- ` Array item ` — [` BomRow `](#output-json-schema-type-bomrow)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BomRow

` object `

One row of a bill of materials.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bom_type ` | ` string ` | Yes | \`normal\`, \`phantom\`, \`purchased\` or \`inseparable\`. |  |
| ` count ` | ` integer ` | Yes | How many are placed. | minimum: ` 0 `; format: ` "uint64" ` |
| ` definition ` | ` string ` | Yes | The components' names, \`; \` between them. |  |
| ` description ` | ` string ` | Yes |  |  |
| ` finish ` | ` string ` | Yes | The part's finish: its finish property, else a free property named \`finish\`; empty when it has none. |  |
| ` item ` | ` integer \| string ` | Yes | Its number: from 1 at the top level, and as text such as \`2.1\` under another row. |  |
| ` material ` | ` string ` | Yes | The physical materials of the definitions' own bodies, \`; \` between them. |  |
| ` part_number ` | ` string ` | Yes |  |  |
| ` revision ` | ` string ` | Yes |  |  |
| ` children ` | ` array \| null ` | No | The parts placed inside it, listed under it. |  |
| ` components ` | ` array \| null ` | No | At the top level: the components' ids. |  |
| ` duplicate ` | ` boolean \| null ` | No | Another row at its level has its number. |  |
| ` each ` | ` integer \| null ` | No | Under another row: how many are in one of that row's component. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` locked ` | ` boolean \| null ` | No | A renumber keeps its number. |  |
| ` mass_g ` | ` number \| null ` | No | With \`mass\`: what one of the row's parts weighs, in grams; null when unknown. | format: ` "double" ` |
| ` properties ` | ` object \| null ` | No | At the top level: their free properties, by name. |  |
| ` provisional ` | ` boolean \| null ` | No | In a numbered view, its number isn't saved yet. |  |
| ` quantity ` | ` number \| null ` | No | When its definitions have a \`bom\_quantity\`: what its placements add up to; null with \`quantity\_unknown\`. | format: ` "double" ` |
| ` quantity_unit ` | ` string \| null ` | No | \`pieces\` or \`mm\`. |  |
| ` quantity_unknown ` | ` string \| null ` | No | \`mixed\` (pieces and a length) or \`invalid\` (a quantity that no longer evaluates). |  |
| ` static ` | ` array \| null ` | No | The values typed in for the component, shown in place of the worked-out ones. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BomRow": {
      "description": "One row of a bill of materials.",
      "properties": {
        "bom_type": {
          "description": "`normal`, `phantom`, `purchased` or `inseparable`.",
          "type": "string"
        },
        "children": {
          "description": "The parts placed inside it, listed under it.",
          "items": {
            "$ref": "#/$defs/BomRow"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "components": {
          "description": "At the top level: the components' ids.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": [
            "array",
            "null"
          ]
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
        "duplicate": {
          "description": "Another row at its level has its number.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "each": {
          "description": "Under another row: how many are in one of that row's component.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finish": {
          "description": "The part's finish: its finish property, else a free property named `finish`; empty when it\nhas none.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "item": {
          "description": "Its number: from 1 at the top level, and as text such as `2.1` under another row.",
          "type": [
            "integer",
            "string"
          ]
        },
        "locked": {
          "description": "A renumber keeps its number.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "mass_g": {
          "description": "With `mass`: what one of the row's parts weighs, in grams; null when unknown.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "material": {
          "description": "The physical materials of the definitions' own bodies, `; ` between them.",
          "type": "string"
        },
        "part_number": {
          "type": "string"
        },
        "properties": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "At the top level: their free properties, by name.",
          "type": [
            "object",
            "null"
          ]
        },
        "provisional": {
          "description": "In a numbered view, its number isn't saved yet.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "quantity": {
          "description": "When its definitions have a `bom_quantity`: what its placements add up to; null with\n`quantity_unknown`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "quantity_unit": {
          "description": "`pieces` or `mm`.",
          "type": [
            "string",
            "null"
          ]
        },
        "quantity_unknown": {
          "description": "`mixed` (pieces and a length) or `invalid` (a quantity that no longer evaluates).",
          "type": [
            "string",
            "null"
          ]
        },
        "revision": {
          "type": "string"
        },
        "static": {
          "description": "The values typed in for the component, shown in place of the worked-out ones.",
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
        "item",
        "part_number",
        "description",
        "revision",
        "bom_type",
        "count",
        "definition",
        "material",
        "finish"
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
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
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
      "description": "`flat`, `top` or `all`.",
      "type": "string"
    },
    "mass": {
      "type": "boolean"
    },
    "numbered": {
      "description": "Whether the view's item numbers are saved.",
      "type": "boolean"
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
      "description": "The rows, by part number; rows without one after them, by name. In a numbered view each\nlevel goes by item number; in all levels each row is followed by the rows under it.",
      "items": {
        "$ref": "#/$defs/BomRow"
      },
      "type": "array"
    },
    "show_purchased_contents": {
      "type": "boolean"
    },
    "show_suppressed_parts": {
      "type": "boolean"
    },
    "total_mass_g": {
      "description": "With `mass`: what the assembly weighs, in grams; null when unknown.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "total_occurrences": {
      "description": "How many occurrences the rows count, children included.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "warnings": {
      "description": "Older links whose suppressed parts may be counted until Update Links reads the source.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "component",
    "levels",
    "group_by",
    "group_children",
    "show_purchased_contents",
    "show_suppressed_parts",
    "mass",
    "rows",
    "total_occurrences",
    "numbered"
  ],
  "title": "Bom",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id or name (default the design); levels?: flat (default: every part at any depth, counted through its subassemblies) | top (the component's direct children, subassemblies as one row each) | all (as top, each subassembly's own rows listed after it, to any depth: items 1.1, 1.1.1, as in the CSV); show_purchased_contents?: true (in all, a purchased part's contents listed under it too); show_suppressed_parts?: true (a part a configuration switches off, with no bodies and a suppressed feature of its own, or a suppressed linked design with all its parts, listed as placed; by default it counts nowhere); group_by?: ["part_number"] (default; components without a part number get a row per definition) | ["definition"]; group_children?: true (a component with a part number is one row, the parts placed inside it listed under it as children: [{item, part_number, description, revision, each, count, definition, material, mass_g?}], not as rows of their own); mass?: true (measures each part: mass_g, what one of the row's parts weighs in grams with what is placed inside it, except what the list shows as rows of their own beside it (in parts only a part's contents are rows of their own, but not a folded part's or a purchased one's, and of an inseparable one's only its purchased parts are), so the rows add up to the assembly; a reference placement adds nothing; null when nothing in it has a body, a body can't be measured or the row's definitions differ); path?: write a .csv (columns item, part_number, description, revision, count, definition, material, quantity, finish, and mass_g with mass) or .json file (children as items 1.1, 1.2…); format?: csv|json (default from the path). Each placement counts as its occurrence's bom_type, else its component's: phantom has no row (what it holds counts here; its own bodies, if it has any, are a row of their own), reference counts nowhere, purchased and inseparable are one row (in flat, an inseparable one's purchased parts are listed too, under it with group_children and a part number); placements of one component that count as different types are different rows → rows: [{item, part_number, description, revision, bom_type, count, definition, finish (the part's finish property, else a free property named finish), material (the physical materials of the definitions' own bodies, "; " between them; a row that weighs what is placed inside it shows the one material all of that shares, else ""), mass_g?, quantity? (when its definitions have a bom_quantity: what its placements add up to, a number with quantity_unit pieces or mm, a placement without one counting 1 piece; null with quantity_unknown mixed (pieces and a length) or invalid (a quantity that no longer evaluates)), components, properties, children?, static? (["material"]: a value typed in for the component, shown in place of the worked-out one)}] sorted by part number, total_occurrences (children included), total_mass_g (with mass: what the assembly weighs, measured from the design rather than added up from rows; null when unknown), numbered (the view's item numbers are saved: assembly.bom.renumber), warnings? (older links whose suppressed parts may be counted until Update Links reads them). In a numbered view each level is listed by item number and a row says provisional (its number not saved yet: a row added since shows the next number at its level, saved by the next change), locked and duplicate when true
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bom",
  "id": "assembly.bom",
  "label": "Bill of Materials",
  "panel": "INSPECT",
  "params": "component?: id or name (default the design); levels?: flat (default: every part at any depth, counted through its subassemblies) | top (the component's direct children, subassemblies as one row each) | all (as top, each subassembly's own rows listed after it, to any depth: items 1.1, 1.1.1, as in the CSV); show_purchased_contents?: true (in all, a purchased part's contents listed under it too); show_suppressed_parts?: true (a part a configuration switches off, with no bodies and a suppressed feature of its own, or a suppressed linked design with all its parts, listed as placed; by default it counts nowhere); group_by?: [\"part_number\"] (default; components without a part number get a row per definition) | [\"definition\"]; group_children?: true (a component with a part number is one row, the parts placed inside it listed under it as children: [{item, part_number, description, revision, each, count, definition, material, mass_g?}], not as rows of their own); mass?: true (measures each part: mass_g, what one of the row's parts weighs in grams with what is placed inside it, except what the list shows as rows of their own beside it (in parts only a part's contents are rows of their own, but not a folded part's or a purchased one's, and of an inseparable one's only its purchased parts are), so the rows add up to the assembly; a reference placement adds nothing; null when nothing in it has a body, a body can't be measured or the row's definitions differ); path?: write a .csv (columns item, part_number, description, revision, count, definition, material, quantity, finish, and mass_g with mass) or .json file (children as items 1.1, 1.2…); format?: csv|json (default from the path). Each placement counts as its occurrence's bom_type, else its component's: phantom has no row (what it holds counts here; its own bodies, if it has any, are a row of their own), reference counts nowhere, purchased and inseparable are one row (in flat, an inseparable one's purchased parts are listed too, under it with group_children and a part number); placements of one component that count as different types are different rows → rows: [{item, part_number, description, revision, bom_type, count, definition, finish (the part's finish property, else a free property named finish), material (the physical materials of the definitions' own bodies, \"; \" between them; a row that weighs what is placed inside it shows the one material all of that shares, else \"\"), mass_g?, quantity? (when its definitions have a bom_quantity: what its placements add up to, a number with quantity_unit pieces or mm, a placement without one counting 1 piece; null with quantity_unknown mixed (pieces and a length) or invalid (a quantity that no longer evaluates)), components, properties, children?, static? ([\"material\"]: a value typed in for the component, shown in place of the worked-out one)}] sorted by part number, total_occurrences (children included), total_mass_g (with mass: what the assembly weighs, measured from the design rather than added up from rows; null when unknown), numbered (the view's item numbers are saved: assembly.bom.renumber), warnings? (older links whose suppressed parts may be counted until Update Links reads them). In a numbered view each level is listed by item number and a row says provisional (its number not saved yet: a row added since shows the next number at its level, saved by the next change), locked and duplicate when true",
  "ribbon": [
    {
      "group": "Assembly",
      "in_menu": true,
      "label": "Bill of Materials",
      "tab": "Parts & Tables"
    },
    {
      "group": "Check",
      "in_menu": true,
      "label": "Bill of Materials",
      "tab": "Inspect"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | unchanged |
| 0.50.0 | metadata changed | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
