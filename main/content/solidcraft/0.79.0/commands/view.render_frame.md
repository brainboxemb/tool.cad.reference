{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.render_frame",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.render_frame.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.render_frame.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.render_frame.json)

Render Frame Guides

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` aspect ` | [` FrameAspect `](#input-json-schema-type-frameaspect) | No | Overlay aspect selection only; output dimensions require render.settings.set. |  |
| ` centre_mark ` | ` boolean ` | No |  |  |
| ` safe_area ` | ` boolean ` | No |  |  |
| ` thirds ` | ` boolean ` | No |  |  |


### Referenced types

#### Input JSON Schema type FrameAspect

` string `

enum: ` ["16:9", "3:2", "1:1", "4:5", "9:16", "custom"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FrameAspect": {
      "enum": [
        "16:9",
        "3:2",
        "1:1",
        "4:5",
        "9:16",
        "custom"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "aspect": {
      "$ref": "#/$defs/FrameAspect",
      "description": "Overlay aspect selection only; output dimensions require render.settings.set."
    },
    "centre_mark": {
      "type": "boolean"
    },
    "safe_area": {
      "type": "boolean"
    },
    "thirds": {
      "type": "boolean"
    }
  },
  "title": "RenderFrame",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` aspect ` | [` FrameAspect `](#output-json-schema-type-frameaspect) | No | Overlay aspect selection only; output dimensions require render.settings.set. |  |
| ` centre_mark ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` safe_area ` | ` boolean ` | No |  |  |
| ` thirds ` | ` boolean ` | No |  |  |


### Referenced types

#### Output JSON Schema type FrameAspect

` string `

enum: ` ["16:9", "3:2", "1:1", "4:5", "9:16", "custom"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FrameAspect": {
      "enum": [
        "16:9",
        "3:2",
        "1:1",
        "4:5",
        "9:16",
        "custom"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "aspect": {
      "$ref": "#/$defs/FrameAspect",
      "description": "Overlay aspect selection only; output dimensions require render.settings.set."
    },
    "centre_mark": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "safe_area": {
      "type": "boolean"
    },
    "thirds": {
      "type": "boolean"
    }
  },
  "title": "RenderFrame",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
aspect?: 16:9|3:2|1:1|4:5|9:16|custom; thirds?, safe_area?, centre_mark?: bool. At least one field. Validated transient overlay request, echoed headlessly; never saves guides, changes output size, evaluates geometry or opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "view.render_frame",
  "label": "Render Frame Guides",
  "panel": "",
  "params": "aspect?: 16:9|3:2|1:1|4:5|9:16|custom; thirds?, safe_area?, centre_mark?: bool. At least one field. Validated transient overlay request, echoed headlessly; never saves guides, changes output size, evaluates geometry or opens a dialog",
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
