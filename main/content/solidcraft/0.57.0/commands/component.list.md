{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.list",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.list.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.list.json)

## Input JSON Schema

List the components as a tree: each with its bodies, features, sketches, construction planes, placements and children, the active component and the pending moves. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` boolean \| null ` | No | With \`compact\`: body names, not their count. Read only with \`compact: true\`. Default: \`false\`. | default: ` null ` |
| ` compact ` | ` boolean \| null ` | No | Counts of bodies, features, sketches and construction planes instead of their names; placements leave out identity transforms; children as occurrence ids. Default: \`false\`. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the components as a tree: each with its bodies, features, sketches, construction planes,\nplacements and children, the active component and the pending moves. The design is not\nchanged.",
  "properties": {
    "bodies": {
      "default": null,
      "description": "With `compact`: body names, not their count. Read only with `compact: true`. Default:\n`false`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "compact": {
      "default": null,
      "description": "Counts of bodies, features, sketches and construction planes instead of their names;\nplacements leave out identity transforms; children as occurrence ids. Default: `false`.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "ListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` integer ` | Yes | The active component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` active_path ` | ` array ` of (` integer `) | Yes | The exact occurrence path selected for authoring, from the root to the active component. Empty for component-only activation, including the design root; no placement is inferred. To restore a nonempty path, call \`component.activate\` with \`component: active\`, \`occurrence\` set to the path's last id, and \`path: active\_path\`. For an empty path, pass only \`component: active\`; omit \`occurrence\` and \`path\`. |  |
| ` components ` | ` array ` of ([` ComponentNode `](#output-json-schema-type-componentnode)) | Yes | The design and its components. |  |
| ` pending_moves ` | ` array ` of (` integer `) | Yes | The occurrences with a move not captured yet, by id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` active_path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` components `

- ` Array item ` — [` ComponentNode `](#output-json-schema-type-componentnode)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` pending_moves `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Referenced types

#### Output JSON Schema type ChildEntry

[` PlacementInfo `](#output-json-schema-type-placementinfo) \| ` integer `

A placement in a component's \`children\`: in full, or with \`compact\` its id.

- ` anyOf 1 ` — [` PlacementInfo `](#output-json-schema-type-placementinfo)
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

#### Output JSON Schema type CompactPlacement

` object `

A placement as \`compact\` \`component.list\` shows it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` grounded ` | ` boolean ` | Yes | Whether it is grounded. |  |
| ` id ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` parent ` | ` integer ` | Yes | The component it sits in, by id (0 is the design). | minimum: ` 0 `; format: ` "uint64" ` |
| ` bom_type ` | ` string \| null ` | No | How this occurrence counts in the bill of materials, in place of its component's type; left out when it counts as its component. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` transform ` | ` array \| null ` | No | Its placement in its parent, as a 4×4 matrix; left out when it is the identity. | minItems: ` 4 `; maxItems: ` 4 ` |


#### Output JSON Schema type ComponentNode

` object `

One component of \`component.list\`; the design itself is the first, with id 0.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` NamesOrCount `](#output-json-schema-type-namesorcount) | Yes | Its bodies by name; with \`compact\` their count unless \`bodies\` is true. |  |
| ` children ` | ` array ` of ([` ChildEntry `](#output-json-schema-type-childentry)) | Yes | The placements it holds. |  |
| ` construction ` | [` NamesOrCount `](#output-json-schema-type-namesorcount) | Yes | Its construction planes, by name; with \`compact\` their count. |  |
| ` features ` | [` NamesOrCount `](#output-json-schema-type-namesorcount) | Yes | Its features other than sketches and construction planes, by name; with \`compact\` their count. |  |
| ` id ` | ` integer ` | Yes | The component, by id (0 is the design). | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` occurrences ` | ` array ` of ([` PlacementEntry `](#output-json-schema-type-placemententry)) | Yes | Where it is placed. |  |
| ` parent ` | ` integer \| null ` | Yes | The component it is in; null for the design. | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketches ` | [` NamesOrCount `](#output-json-schema-type-namesorcount) | Yes | Its sketches, by name; with \`compact\` their count. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` link ` | ` integer \| null ` | No | The linked component that keeps this one for a component of its linked design (see \`component.links\`): it is changed in that design, not here. | minimum: ` 0 `; format: ` "uint64" ` |


#### Output JSON Schema type NamesOrCount

` array ` of (` string `) \| ` integer `

Names, or with \`compact\` how many there are.

- ` anyOf 1 ` — ` array ` of (` string `)
    - ` Array item ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

#### Output JSON Schema type PlacementEntry

[` PlacementInfo `](#output-json-schema-type-placementinfo) \| [` CompactPlacement `](#output-json-schema-type-compactplacement)

A placement in a component's \`occurrences\`: in full, or compact.

- ` anyOf 1 ` — [` PlacementInfo `](#output-json-schema-type-placementinfo)
- ` anyOf 2 ` — [` CompactPlacement `](#output-json-schema-type-compactplacement)

#### Output JSON Schema type PlacementInfo

` object `

A placement as \`component.list\` shows it, in full.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component it places, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` grounded ` | ` boolean ` | Yes | Whether it is grounded. |  |
| ` id ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` parent ` | ` integer ` | Yes | The component it sits in, by id (0 is the design). | minimum: ` 0 `; format: ` "uint64" ` |
| ` transform ` | ` array ` of (` array ` of (` number `)) | Yes | Its placement in its parent, as a 4×4 matrix. | minItems: ` 4 `; maxItems: ` 4 ` |
| ` bom_type ` | ` string \| null ` | No | How this occurrence counts in the bill of materials, in place of its component's type; left out when it counts as its component. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ChildEntry": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlacementInfo"
        },
        {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A placement in a component's `children`: in full, or with `compact` its id."
    },
    "CompactPlacement": {
      "description": "A placement as `compact` `component.list` shows it.",
      "properties": {
        "bom_type": {
          "description": "How this occurrence counts in the bill of materials, in place of its component's type;\nleft out when it counts as its component.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "grounded": {
          "description": "Whether it is grounded.",
          "type": "boolean"
        },
        "id": {
          "description": "The occurrence, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "parent": {
          "description": "The component it sits in, by id (0 is the design).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "transform": {
          "description": "Its placement in its parent, as a 4×4 matrix; left out when it is the identity.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "parent",
        "grounded"
      ],
      "type": "object"
    },
    "ComponentNode": {
      "description": "One component of `component.list`; the design itself is the first, with id 0.",
      "properties": {
        "bodies": {
          "$ref": "#/$defs/NamesOrCount",
          "description": "Its bodies by name; with `compact` their count unless `bodies` is true."
        },
        "children": {
          "description": "The placements it holds.",
          "items": {
            "$ref": "#/$defs/ChildEntry"
          },
          "type": "array"
        },
        "construction": {
          "$ref": "#/$defs/NamesOrCount",
          "description": "Its construction planes, by name; with `compact` their count."
        },
        "features": {
          "$ref": "#/$defs/NamesOrCount",
          "description": "Its features other than sketches and construction planes, by name; with `compact` their count."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The component, by id (0 is the design).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "link": {
          "description": "The linked component that keeps this one for a component of its linked design (see\n`component.links`): it is changed in that design, not here.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "occurrences": {
          "description": "Where it is placed.",
          "items": {
            "$ref": "#/$defs/PlacementEntry"
          },
          "type": "array"
        },
        "parent": {
          "description": "The component it is in; null for the design.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "sketches": {
          "$ref": "#/$defs/NamesOrCount",
          "description": "Its sketches, by name; with `compact` their count."
        }
      },
      "required": [
        "id",
        "name",
        "parent",
        "bodies",
        "features",
        "sketches",
        "construction",
        "occurrences",
        "children"
      ],
      "type": "object"
    },
    "NamesOrCount": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "Names, or with `compact` how many there are."
    },
    "PlacementEntry": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlacementInfo"
        },
        {
          "$ref": "#/$defs/CompactPlacement"
        }
      ],
      "description": "A placement in a component's `occurrences`: in full, or compact."
    },
    "PlacementInfo": {
      "description": "A placement as `component.list` shows it, in full.",
      "properties": {
        "bom_type": {
          "description": "How this occurrence counts in the bill of materials, in place of its component's type;\nleft out when it counts as its component.",
          "type": [
            "string",
            "null"
          ]
        },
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
        "grounded": {
          "description": "Whether it is grounded.",
          "type": "boolean"
        },
        "id": {
          "description": "The occurrence, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "parent": {
          "description": "The component it sits in, by id (0 is the design).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "transform": {
          "description": "Its placement in its parent, as a 4×4 matrix.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": "array"
        }
      },
      "required": [
        "id",
        "component",
        "parent",
        "name",
        "transform",
        "grounded"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.list` returns.",
  "properties": {
    "active": {
      "description": "The active component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "active_path": {
      "description": "The exact occurrence path selected for authoring, from the root to the active component.\nEmpty for component-only activation, including the design root; no placement is inferred.\nTo restore a nonempty path, call `component.activate` with `component: active`,\n`occurrence` set to the path's last id, and `path: active_path`.\nFor an empty path, pass only `component: active`; omit `occurrence` and `path`.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "components": {
      "description": "The design and its components.",
      "items": {
        "$ref": "#/$defs/ComponentNode"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pending_moves": {
      "description": "The occurrences with a move not captured yet, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "active",
    "active_path",
    "components",
    "pending_moves"
  ],
  "title": "ListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
compact?: bool (counts of bodies, features, sketches and construction planes instead of their names; occurrences leave out identity transforms; children as occurrence ids); bodies?: bool (with compact: body names, not their count). An occurrence's transform is a column-major 4×4 (m[column][row]) with the translation in the last column. occurrence.move's matrix is that same placement row by row: three rows, the translation in the last column of each
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "component.list",
  "label": "List Components",
  "panel": "",
  "params": "compact?: bool (counts of bodies, features, sketches and construction planes instead of their names; occurrences leave out identity transforms; children as occurrence ids); bodies?: bool (with compact: body names, not their count). An occurrence's transform is a column-major 4×4 (m[column][row]) with the translation in the last column. occurrence.move's matrix is that same placement row by row: three rows, the translation in the last column of each",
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
| [0.61.0](../../0.61.0/commands/component.list.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.list.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/component.list.md) | metadata changed | unchanged |
| [0.50.0](../../0.50.0/commands/component.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.list.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/component.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
