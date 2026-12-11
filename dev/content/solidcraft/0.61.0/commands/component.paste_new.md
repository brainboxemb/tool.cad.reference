{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "component.paste_new",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/component.paste_new.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/component.paste_new.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/component.paste_new.json)

## Input JSON Schema

Paste New: an independent copy of a component, with its nested components, features, bodies, materials, styles, joints and motion, placed at the source placement's transform (pending moves included) moved by \`translate\`. Unlike \`occurrence.copy\`, the copy shares nothing with the original. A body reassigned from outside becomes base geometry; links kept to outside things and joints omitted at the boundary are listed in \`notices\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component to copy, by id or name (not the design). |  |
| ` in_place ` | ` boolean \| null ` | No | \`false\`: the copy has the source transform within its parent. \`true\`: it sits where the source placement is in the world, and \`translate\` is along the world axes. Default: \`false\`. | default: ` null ` |
| ` occurrence ` | [` OccurrenceRef `](#input-json-schema-type-occurrenceref) | No | The source placement, by id or name; it must place \`component\`. Default: the component's first placement. |  |
| ` parent ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | The component the copy goes in, by id or name. Default: the source placement's parent. It may not be the component or one inside it. |  |
| ` parent_path ` | [` PlacementPath `](#input-json-schema-type-placementpath) | No | With \`in\_place: true\`: the placement of \`parent\` to place the copy by, as occurrence ids from the top (up to 64; none is the design). Read only with \`in\_place: true\`. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | The source placement's exact path, as occurrence ids from the top of the design (1 to 64), ending in the placement copied. |  |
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
  "description": "Paste New: an independent copy of a component, with its nested components, features, bodies,\nmaterials, styles, joints and motion, placed at the source placement's transform (pending\nmoves included) moved by `translate`. Unlike `occurrence.copy`, the copy shares nothing with\nthe original. A body reassigned from outside becomes base geometry; links kept to outside\nthings and joints omitted at the boundary are listed in `notices`.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component to copy, by id or name (not the design)."
    },
    "in_place": {
      "default": null,
      "description": "`false`: the copy has the source transform within its parent. `true`: it sits where the\nsource placement is in the world, and `translate` is along the world axes. Default:\n`false`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceRef",
      "description": "The source placement, by id or name; it must place `component`. Default: the component's\nfirst placement."
    },
    "parent": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component the copy goes in, by id or name. Default: the source placement's parent. It\nmay not be the component or one inside it."
    },
    "parent_path": {
      "$ref": "#/$defs/PlacementPath",
      "description": "With `in_place: true`: the placement of `parent` to place the copy by, as occurrence ids\nfrom the top (up to 64; none is the design). Read only with `in_place: true`."
    },
    "path": {
      "$ref": "#/$defs/OccurrencePath",
      "description": "The source placement's exact path, as occurrence ids from the top of the design (1 to 64),\nending in the placement copied."
    },
    "translate": {
      "$ref": "#/$defs/Move3",
      "description": "Move the copy by this much, in mm (up to 1e9). Default: no move."
    }
  },
  "required": [
    "component"
  ],
  "title": "PasteNewParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.paste\_new\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many bodies the copy has. | minimum: ` 0 `; format: ` "uint" ` |
| ` component ` | ` integer ` | Yes | The copy of the component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` components ` | ` integer ` | Yes | How many components were made: the copy and what is inside it. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` array ` of (` integer `) | Yes | The new features, by id. |  |
| ` frozen_bodies ` | ` array ` of (` string `) | Yes | The bodies copied as frozen geometry (their features stay with the original). |  |
| ` notices ` | ` array ` of (` string `) | Yes | What was left behind or kept pointing outside the copy: links to bodies, sketches, planes, parameters and features outside it, and joints and motion across its boundary. |  |
| ` occurrence ` | ` integer ` | Yes | Its placement, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` frozen_bodies `

- ` Array item ` — ` string `

### Structure: ` notices `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.paste_new` returns.",
  "properties": {
    "bodies": {
      "description": "How many bodies the copy has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "component": {
      "description": "The copy of the component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "components": {
      "description": "How many components were made: the copy and what is inside it.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "features": {
      "description": "The new features, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frozen_bodies": {
      "description": "The bodies copied as frozen geometry (their features stay with the original).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "notices": {
      "description": "What was left behind or kept pointing outside the copy: links to bodies, sketches, planes,\nparameters and features outside it, and joints and motion across its boundary.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "occurrence": {
      "description": "Its placement, by id.",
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
    "component",
    "occurrence",
    "features",
    "components",
    "bodies",
    "frozen_bodies",
    "notices"
  ],
  "title": "PasteNewResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: independently copy its nested definition graph and history, materials and styles; occurrence?, path?: selected source placement; parent?: component the copy goes in (default: the source placement's; not the component or one inside it); in_place?, parent_path?: as occurrence.copy; translate?: [x,y,z]. Reassigned external bodies become base geometry; retained external links and omitted boundary joints are reported
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "paste",
  "id": "component.paste_new",
  "label": "Paste New",
  "panel": "",
  "params": "component: independently copy its nested definition graph and history, materials and styles; occurrence?, path?: selected source placement; parent?: component the copy goes in (default: the source placement's; not the component or one inside it); in_place?, parent_path?: as occurrence.copy; translate?: [x,y,z]. Reassigned external bodies become base geometry; retained external links and omitted boundary joints are reported",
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
| [0.57.0](../../0.57.0/commands/component.paste_new.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.paste_new.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.paste_new.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.paste_new.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/component.paste_new.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.paste_new.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.paste_new.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.paste_new.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.paste_new.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.paste_new.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.paste_new.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
