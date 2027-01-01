{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "browser.move",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/browser.move.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/browser.move.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/browser.move.json)

## Input JSON Schema

Move items and groups in a Browser folder: into a group or to the folder's top level, before an item or group or at the end. A group can't go into itself or past 8 levels. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` folder ` | [` BrowserFolder `](#input-json-schema-type-browserfolder) | Yes |  |  |
| ` items ` | [` MovedEntries `](#input-json-schema-type-movedentries) | Yes | What to move: item keys (strings) and group ids (numbers), at least one. |  |
| ` before ` | [` BeforeEntry `](#input-json-schema-type-beforeentry) \| ` null ` | No | Put them before this item key or group id, in the list they go into. Default: the end. |  |
| ` component ` | ` integer \| null ` | No | The component whose folder it is. Default: 0, the design. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` group ` | [` GroupId `](#input-json-schema-type-groupid) \| ` null ` | No | The group to move them into. Default: the folder's top level. |  |


### Structure: ` before `

- ` anyOf 1 ` — [` BeforeEntry `](#input-json-schema-type-beforeentry)
- ` anyOf 2 ` — ` null `

### Structure: ` group `

- ` anyOf 1 ` — [` GroupId `](#input-json-schema-type-groupid)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BeforeEntry

` string ` \| ` integer `

An item key (text) or a group id (a number).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type BrowserFolder

` string `

A browser folder: bodies, sketches, construction, welds (the Welds folder), weld\_symbols (the Annotations folder's weld symbols) or components (the placed sub-components). enum: ` ["bodies", "sketches", "construction", "welds", "weld_symbols", "components"] `


#### Input JSON Schema type GroupId

` integer `

A browser group's id (see \`browser.group\`). minimum: ` 0 `


#### Input JSON Schema type MovedEntries

` array ` of (` string ` \| ` integer `)

Item keys (strings) and group ids (numbers); a number is always a group. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — ` string ` \| ` integer `
    - ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 256 `
    - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "BeforeEntry": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "An item key (text) or a group id (a number)."
    },
    "BrowserFolder": {
      "description": "A browser folder: bodies, sketches, construction, welds (the Welds folder), weld_symbols (the Annotations folder's weld symbols) or components (the placed sub-components).",
      "enum": [
        "bodies",
        "sketches",
        "construction",
        "welds",
        "weld_symbols",
        "components"
      ],
      "type": "string"
    },
    "GroupId": {
      "description": "A browser group's id (see `browser.group`).",
      "minimum": 0,
      "type": "integer"
    },
    "MovedEntries": {
      "description": "Item keys (strings) and group ids (numbers); a number is always a group.",
      "items": {
        "anyOf": [
          {
            "maxLength": 256,
            "minLength": 1,
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ]
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move items and groups in a Browser folder: into a group or to the folder's top level, before\nan item or group or at the end. A group can't go into itself or past 8 levels. One undo step.",
  "properties": {
    "before": {
      "anyOf": [
        {
          "$ref": "#/$defs/BeforeEntry"
        },
        {
          "type": "null"
        }
      ],
      "description": "Put them before this item key or group id, in the list they go into. Default: the end."
    },
    "component": {
      "default": null,
      "description": "The component whose folder it is. Default: 0, the design.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "folder": {
      "$ref": "#/$defs/BrowserFolder"
    },
    "group": {
      "anyOf": [
        {
          "$ref": "#/$defs/GroupId"
        },
        {
          "type": "null"
        }
      ],
      "description": "The group to move them into. Default: the folder's top level."
    },
    "items": {
      "$ref": "#/$defs/MovedEntries",
      "description": "What to move: item keys (strings) and group ids (numbers), at least one."
    }
  },
  "required": [
    "folder",
    "items"
  ],
  "title": "BrowserMoveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.move\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` integer \| null ` | Yes | The group they went into, or \`null\` for the folder's top level. | minimum: ` 0 `; format: ` "uint64" ` |
| ` items ` | ` array ` of ([` EntryKey `](#output-json-schema-type-entrykey)) | Yes | What was moved, as given. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` items `

- ` Array item ` — [` EntryKey `](#output-json-schema-type-entrykey)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type EntryKey

` integer ` \| ` string `

An item key or a group id in a reply.

- ` anyOf 1 ` — ` integer `: A group, by id. minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 2 ` — ` string `: An item, by key.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "EntryKey": {
      "anyOf": [
        {
          "description": "A group, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        {
          "description": "An item, by key.",
          "type": "string"
        }
      ],
      "description": "An item key or a group id in a reply."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.move` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "description": "The group they went into, or `null` for the folder's top level.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "items": {
      "description": "What was moved, as given.",
      "items": {
        "$ref": "#/$defs/EntryKey"
      },
      "type": "array"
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
    "items",
    "group"
  ],
  "title": "BrowserMoved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
folder, component?, items: [keys (strings) and group ids (numbers)]; group?: id (into it; omit for the folder's top level); before?: key or group id (position in it; default the end). A group cannot go into itself or past 8 levels
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "reorder",
  "id": "browser.move",
  "label": "Move Browser Items",
  "panel": "",
  "params": "folder, component?, items: [keys (strings) and group ids (numbers)]; group?: id (into it; omit for the folder's top level); before?: key or group id (position in it; default the end). A group cannot go into itself or past 8 levels",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
