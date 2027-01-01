{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "browser.name_order",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/browser.name_order.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/browser.name_order.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/browser.name_order.json)

## Input JSON Schema

Set the display order under one assembly, keeping placements in their folders.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | ` string ` | Yes | Manual keeps the existing order, including any drag-and-drop changes. | enum: ` ["manual", "ascending", "descending"] ` |
| ` path ` | [` PlacementPath `](#input-json-schema-type-placementpath) | Yes | Occurrence ids from the design down. The empty path means the design. |  |


### Referenced types

#### Input JSON Schema type PlacementPath

` array ` of (` integer `)

A placement, by the occurrence ids from the design down. minItems: ` 0 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "PlacementPath": {
      "description": "A placement, by the occurrence ids from the design down.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 0,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set the display order under one assembly, keeping placements in their folders.",
  "properties": {
    "direction": {
      "description": "Manual keeps the existing order, including any drag-and-drop changes.",
      "enum": [
        "manual",
        "ascending",
        "descending"
      ],
      "type": "string"
    },
    "path": {
      "$ref": "#/$defs/PlacementPath",
      "description": "Occurrence ids from the design down. The empty path means the design."
    }
  },
  "required": [
    "path",
    "direction"
  ],
  "title": "BrowserNameOrderParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.order\` and \`browser.name\_order\` return: nothing but the warnings.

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
  "description": "What `browser.order` and `browser.name_order` return: nothing but the warnings.",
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
path: [occurrence ids] ([] for the root), direction: ascending|descending|manual. Sorts each folder separately. Saves the Browser order for this placement only, without an Undo step.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "reorder",
  "id": "browser.name_order",
  "label": "Sort Placements by Name",
  "panel": "",
  "params": "path: [occurrence ids] ([] for the root), direction: ascending|descending|manual. Sorts each folder separately. Saves the Browser order for this placement only, without an Undo step.",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
