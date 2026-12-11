{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "browser.order",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/browser.order.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/browser.order.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/browser.order.json)

## Input JSON Schema

Set the display order of a Browser folder. An item that sits in a group belongs to the group's list only. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` folder ` | [` OrderFolder `](#input-json-schema-type-orderfolder) | Yes |  |  |
| ` component ` | ` integer \| null ` | No | The component whose folder it is. Default: 0, the design. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` order ` | [` OrderEntries `](#input-json-schema-type-orderentries) | No | The display order: item keys (strings) and top-level group ids (numbers); for \`components\`, the ids of the components placed in it. Empty or left out: the folder goes back to its default order. |  |


### Referenced types

#### Input JSON Schema type OrderEntries

` array ` of (` string ` \| ` integer `)

Item keys (strings) and top-level group ids (numbers); a number is always a group. minItems: ` 0 `; maxItems: ` 10000 `

- ` Array item ` — ` string ` \| ` integer `
    - ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 256 `
    - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type OrderFolder

` string `

A browser folder: bodies, sketches, construction or components. enum: ` ["bodies", "sketches", "construction", "components"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "OrderEntries": {
      "description": "Item keys (strings) and top-level group ids (numbers); a number is always a group.",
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
      "minItems": 0,
      "type": "array"
    },
    "OrderFolder": {
      "description": "A browser folder: bodies, sketches, construction or components.",
      "enum": [
        "bodies",
        "sketches",
        "construction",
        "components"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set the display order of a Browser folder. An item that sits in a group belongs to the\ngroup's list only. One undo step.",
  "properties": {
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
      "$ref": "#/$defs/OrderFolder"
    },
    "order": {
      "$ref": "#/$defs/OrderEntries",
      "description": "The display order: item keys (strings) and top-level group ids (numbers); for\n`components`, the ids of the components placed in it. Empty or left out: the folder goes\nback to its default order."
    }
  },
  "required": [
    "folder"
  ],
  "title": "BrowserOrderParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.order\` returns: nothing but the warnings.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.order` returns: nothing but the warnings.",
  "properties": {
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
    }
  },
  "title": "BrowserOrdered",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
folder: bodies|sketches|construction|components, component?, order: [keys (strings) and top-level group ids (numbers)] (display order; for `components`, the ids of the components placed in it)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "reorder",
  "id": "browser.order",
  "label": "Order Browser Items",
  "panel": "",
  "params": "folder: bodies|sketches|construction|components, component?, order: [keys (strings) and top-level group ids (numbers)] (display order; for `components`, the ids of the components placed in it)",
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
| [0.61.0](../../0.61.0/commands/browser.order.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/browser.order.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/browser.order.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/browser.order.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/browser.order.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/browser.order.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/browser.order.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/browser.order.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/browser.order.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/browser.order.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/browser.order.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
