{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "occurrence.copy",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/occurrence.copy.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/occurrence.copy.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/occurrence.copy.json)

## Input JSON Schema

Place a component again (Paste as an instance): a new occurrence of the same component, which shares its contents, at the selected placement's transform (pending moves included) moved by \`translate\`. Give the \`occurrence\` to copy, or the \`component\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | The component to place again, by id or name: its first placement is copied. Read only without \`occurrence\`. |  |
| ` in_place ` | ` boolean \| null ` | No | \`false\`: the copy has the selected transform within its parent. \`true\`: it sits where the selected placement is in the world, and \`translate\` is along the world axes. Default: \`false\`. | default: ` null ` |
| ` occurrence ` | [` OccurrenceRef `](#input-json-schema-type-occurrenceref) | No | The placement to copy, by id or name. When given, \`component\` is not read. |  |
| ` parent ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | The component the copy goes in, by id or name. Default: the copied placement's parent. |  |
| ` parent_path ` | [` PlacementPath `](#input-json-schema-type-placementpath) | No | With \`in\_place: true\`: the placement of \`parent\` to place the copy by, as occurrence ids from the top (up to 64; none is the design). A parent placed more than once puts the copy in every instance. Default: the parent's only placement, else the active one. Read only with \`in\_place: true\`. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | The placement's exact path, as occurrence ids from the top of the design (1 to 64), ending in the placement copied. Needed for a placement inside a component placed more than once, with \`in\_place\`. |  |
| ` translate ` | [` Move3 `](#input-json-schema-type-move3) | No | Move the copy by this much, in mm (up to 1e9). Default: no move. |  |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type Move3

` array ` of (` number `) \| ` object `

A move in mm, how far along X, Y and Z: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OccurrenceRef

` number \| string `

An occurrence's id (a number) or its name.


#### Input JSON Schema type PlacementPath

` array ` of (` integer `)

An exact placement path: up to 64 occurrence ids from the root down; empty for the design itself. maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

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
    "Move3": {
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
      "description": "A move in mm, how far along X, Y and Z: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OccurrenceRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "PlacementPath": {
      "description": "An exact placement path: up to 64 occurrence ids from the root down; empty for the design itself.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "occurrence"
      ]
    },
    {
      "required": [
        "component"
      ]
    }
  ],
  "description": "Place a component again (Paste as an instance): a new occurrence of the same component, which\nshares its contents, at the selected placement's transform (pending moves included) moved by\n`translate`. Give the `occurrence` to copy, or the `component`.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component to place again, by id or name: its first placement is copied. Read only\nwithout `occurrence`."
    },
    "in_place": {
      "default": null,
      "description": "`false`: the copy has the selected transform within its parent. `true`: it sits where the\nselected placement is in the world, and `translate` is along the world axes. Default:\n`false`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceRef",
      "description": "The placement to copy, by id or name. When given, `component` is not read."
    },
    "parent": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component the copy goes in, by id or name. Default: the copied placement's parent."
    },
    "parent_path": {
      "$ref": "#/$defs/PlacementPath",
      "description": "With `in_place: true`: the placement of `parent` to place the copy by, as occurrence ids\nfrom the top (up to 64; none is the design). A parent placed more than once puts the copy\nin every instance. Default: the parent's only placement, else the active one. Read only\nwith `in_place: true`."
    },
    "path": {
      "$ref": "#/$defs/OccurrencePath",
      "description": "The placement's exact path, as occurrence ids from the top of the design (1 to 64),\nending in the placement copied. Needed for a placement inside a component placed more\nthan once, with `in_place`."
    },
    "translate": {
      "$ref": "#/$defs/Move3",
      "description": "Move the copy by this much, in mm (up to 1e9). Default: no move."
    }
  },
  "title": "CopyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`occurrence.copy\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component it places, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence ` | ` integer ` | Yes | The new placement, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `occurrence.copy` returns.",
  "properties": {
    "component": {
      "description": "The component it places, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "occurrence": {
      "description": "The new placement, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "occurrence",
    "component"
  ],
  "title": "CopyResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component (or occurrence): what to place again; path?: validates selected occurrence; parent?: component (default: the same parent); translate?: [x,y,z]; in_place?: bool (default false: the selected transform within the parent; true: where the selected placement is in the world, translate in world axes; a parent placed more than once is placed by parent_path?, else the active placement, and every instance gets the copy). Copies the selected effective transform, including pending moves
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "copy",
  "id": "occurrence.copy",
  "label": "Paste (Instance)",
  "panel": "",
  "params": "component (or occurrence): what to place again; path?: validates selected occurrence; parent?: component (default: the same parent); translate?: [x,y,z]; in_place?: bool (default false: the selected transform within the parent; true: where the selected placement is in the world, translate in world axes; a parent placed more than once is placed by parent_path?, else the active placement, and every instance gets the copy). Copies the selected effective transform, including pending moves",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/occurrence.copy.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/occurrence.copy.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/occurrence.copy.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/occurrence.copy.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/occurrence.copy.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/occurrence.copy.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/occurrence.copy.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/occurrence.copy.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/occurrence.copy.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/occurrence.copy.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/occurrence.copy.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
