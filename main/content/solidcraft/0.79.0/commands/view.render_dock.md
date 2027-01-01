{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.render_dock",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.render_dock.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.render_dock.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.render_dock.json)

Move Render Dock

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` panel ` | [` RenderPanel `](#input-json-schema-type-renderpanel) | Yes |  |  |
| ` side ` | [` DockSide `](#input-json-schema-type-dockside) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DockSide

` string `

enum: ` ["left", "right"] `


#### Input JSON Schema type RenderPanel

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

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` panel ` | [` RenderPanel `](#output-json-schema-type-renderpanel) | Yes |  |  |
| ` side ` | [` DockSide `](#output-json-schema-type-dockside) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Referenced types

#### Output JSON Schema type DockSide

` string `

enum: ` ["left", "right"] `


#### Output JSON Schema type RenderPanel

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
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "RENDER"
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
| 0.73.0 | metadata changed | unchanged |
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
