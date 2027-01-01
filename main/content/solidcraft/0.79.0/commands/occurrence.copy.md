{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "occurrence.copy",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/occurrence.copy.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/occurrence.copy.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/occurrence.copy.json)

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
| ` independent ` | ` array ` of ([` IndependentPlacement `](#output-json-schema-type-independentplacement)) | No | When a Combine had used up a body of the part, tools not kept: the new placement places a copy of the part of its own instead (then \`occurrence\` and \`component\` are the copy's), and why. Left out otherwise. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` independent `

- ` Array item ` — [` IndependentPlacement `](#output-json-schema-type-independentplacement)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type IndependentPlacement

` object `

A part placed again after a Combine used up one of its bodies, tools not kept. Placed again, the part would lose that body at every placement, and the Combine refuses that. So the new placements place a copy of the part of its own, made as Paste New makes it: the part as it is shown, without that body, unlinked from it. The Combine keeps the placement it used.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body it used up. |  |
| ` combine ` | ` string ` | Yes | The Combine that used up a body of \`part\`. |  |
| ` component ` | ` integer ` | Yes | The copy, by component id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` copy ` | ` string ` | Yes | The copy of its own that the new placements place, unlinked from \`part\`. |  |
| ` part ` | ` string ` | Yes | The part placed again. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "IndependentPlacement": {
      "description": "A part placed again after a Combine used up one of its bodies, tools not kept. Placed again,\nthe part would lose that body at every placement, and the Combine refuses that. So the new\nplacements place a copy of the part of its own, made as Paste New makes it: the part as it is\nshown, without that body, unlinked from it. The Combine keeps the placement it used.",
      "properties": {
        "body": {
          "description": "The body it used up.",
          "type": "string"
        },
        "combine": {
          "description": "The Combine that used up a body of `part`.",
          "type": "string"
        },
        "component": {
          "description": "The copy, by component id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "copy": {
          "description": "The copy of its own that the new placements place, unlinked from `part`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "part": {
          "description": "The part placed again.",
          "type": "string"
        }
      },
      "required": [
        "part",
        "copy",
        "component",
        "combine",
        "body"
      ],
      "type": "object"
    }
  },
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
    "independent": {
      "description": "When a Combine had used up a body of the part, tools not kept: the new placement places a\ncopy of the part of its own instead (then `occurrence` and `component` are the copy's), and\nwhy. Left out otherwise.",
      "items": {
        "$ref": "#/$defs/IndependentPlacement"
      },
      "type": "array"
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
component (or occurrence): what to place again; path?: validates selected occurrence; parent?: component (default: the same parent); translate?: [x,y,z]; in_place?: bool (default false: the selected transform within the parent; true: where the selected placement is in the world, translate in world axes; a parent placed more than once is placed by parent_path?, else the active placement, and every instance gets the copy). Copies the selected effective transform, including pending moves. A part a Combine used up a body of, tools not kept, would lose it at every placement: it is placed as a copy of its own, made as Paste New makes it, and `independent` says so
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "copy",
  "id": "occurrence.copy",
  "label": "Paste (Instance)",
  "panel": "",
  "params": "component (or occurrence): what to place again; path?: validates selected occurrence; parent?: component (default: the same parent); translate?: [x,y,z]; in_place?: bool (default false: the selected transform within the parent; true: where the selected placement is in the world, translate in world axes; a parent placed more than once is placed by parent_path?, else the active placement, and every instance gets the copy). Copies the selected effective transform, including pending moves. A part a Combine used up a body of, tools not kept, would lose it at every placement: it is placed as a copy of its own, made as Paste New makes it, and `independent` says so",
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
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
