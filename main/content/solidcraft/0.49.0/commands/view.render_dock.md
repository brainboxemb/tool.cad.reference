{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "view.render_dock",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/view.render_dock.html"
}

Move Render Dock

[Registry JSON](../../../../solidcraft/0.49.0/commands/view.render_dock.json)

[Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/view.render_dock.json)

## Input JSON Schema

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` panel ` | ` RenderPanel ` | Yes |  |
| ` side ` | ` DockSide ` | Yes |  |


### Referenced types

#### ` DockSide `

` string `

enum: ` ["left", "right"] `


#### ` RenderPanel `

` string `

enum: ` ["inspector", "browser"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DockSide": {
      "enum": [
        "left",
        "right"
      ],
      "type": "string"
    },
    "RenderPanel": {
      "enum": [
        "inspector",
        "browser"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "panel": {
      "$ref": "#/$defs/RenderPanel"
    },
    "side": {
      "$ref": "#/$defs/DockSide"
    }
  },
  "required": [
    "panel",
    "side"
  ],
  "title": "RenderDock",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` panel ` | ` RenderPanel ` | Yes |  |
| ` side ` | ` DockSide ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


### Referenced types

#### ` DockSide `

` string `

enum: ` ["left", "right"] `


#### ` RenderPanel `

` string `

enum: ` ["inspector", "browser"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DockSide": {
      "enum": [
        "left",
        "right"
      ],
      "type": "string"
    },
    "RenderPanel": {
      "enum": [
        "inspector",
        "browser"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "panel": {
      "$ref": "#/$defs/RenderPanel"
    },
    "side": {
      "$ref": "#/$defs/DockSide"
    }
  },
  "required": [
    "panel",
    "side"
  ],
  "title": "RenderDock",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
panel: inspector|browser; side: left|right → {panel, side}; Render dock UI preference; headless echo only, no document edits or undo
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "view.render_dock",
  "label": "Move Render Dock",
  "panel": "SCENE",
  "params": "panel: inspector|browser; side: left|right → {panel, side}; Render dock UI preference; headless echo only, no document edits or undo",
  "shortcut": null,
  "tab": "RENDER"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.50.0](../../0.50.0/commands/view.render_dock.md) | unchanged | unchanged |
| 0.49.0 (current) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.render_dock.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.render_dock.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.render_dock.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.render_dock.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
