{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "tab.view.link",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/tab.view.link.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/tab.view.link.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/tab.view.link.json)

## Input JSON Schema

\`tab.view.link\`: choose which camera components the visible Model views share.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | [` TabViewLinkMode `](#input-json-schema-type-tabviewlinkmode) | Yes |  |  |
| ` window ` | ` integer \| null ` | No | The target window. Defaults to the last focused window. | minimum: ` 0 `; format: ` "uint32" ` |


### Referenced types

#### Input JSON Schema type TabViewLinkMode

` string `

Which camera components are linked across the visible Model views. enum: ` ["off", "orientation", "zoom", "both"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "TabViewLinkMode": {
      "description": "Which camera components are linked across the visible Model views.",
      "enum": [
        "off",
        "orientation",
        "zoom",
        "both"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`tab.view.link`: choose which camera components the visible Model views share.",
  "properties": {
    "mode": {
      "$ref": "#/$defs/TabViewLinkMode"
    },
    "window": {
      "description": "The target window. Defaults to the last focused window.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "mode"
  ],
  "title": "TabViewLinkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`tab.view.link\`: choose which camera components the visible Model views share.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | [` TabViewLinkMode `](#output-json-schema-type-tabviewlinkmode) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` window ` | ` integer \| null ` | No | The target window. Defaults to the last focused window. | minimum: ` 0 `; format: ` "uint32" ` |


### Referenced types

#### Output JSON Schema type TabViewLinkMode

` string `

Which camera components are linked across the visible Model views. enum: ` ["off", "orientation", "zoom", "both"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "TabViewLinkMode": {
      "description": "Which camera components are linked across the visible Model views.",
      "enum": [
        "off",
        "orientation",
        "zoom",
        "both"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`tab.view.link`: choose which camera components the visible Model views share.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mode": {
      "$ref": "#/$defs/TabViewLinkMode"
    },
    "window": {
      "description": "The target window. Defaults to the last focused window.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "mode"
  ],
  "title": "TabViewLinkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
window?: id (default: last focused); mode: off|orientation|zoom|both → window, mode; sets how visible Model views share camera changes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "tab.view.link",
  "label": "Link Cameras Between Views",
  "panel": "",
  "params": "window?: id (default: last focused); mode: off|orientation|zoom|both → window, mode; sets how visible Model views share camera changes",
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
| [0.61.0](../../0.61.0/commands/tab.view.link.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.view.link.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.view.link.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.view.link.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.view.link.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.view.link.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.view.link.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.view.link.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
