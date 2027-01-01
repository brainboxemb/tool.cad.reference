{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.graphics_preset",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.graphics_preset.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.graphics_preset.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.graphics_preset.json)

## Input JSON Schema

\`view.graphics\_preset\`: one preset for ambient occlusion, tessellation and supersampling. Default: ambient occlusion on, Normal, no supersampling. Quality: ambient occlusion on, Fine, adaptive 2x supersampling. Performance: no ambient occlusion, Normal, no supersampling. MSAA stays independent. A display setting the app keeps; the design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` preset ` | [` GraphicsPreset `](#input-json-schema-type-graphicspreset) | Yes | \`default\`, \`performance\` or \`quality\`. |  |


### Referenced types

#### Input JSON Schema type GraphicsPreset

` string `

A graphics preset. enum: ` ["default", "performance", "quality"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "GraphicsPreset": {
      "description": "A graphics preset.",
      "enum": [
        "default",
        "performance",
        "quality"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.graphics_preset`: one preset for ambient occlusion, tessellation and supersampling.\nDefault: ambient occlusion on, Normal, no supersampling. Quality: ambient occlusion on, Fine, adaptive 2x supersampling. Performance: no ambient\nocclusion, Normal, no supersampling. MSAA stays independent. A display setting the app keeps;\nthe design is not changed.",
  "properties": {
    "preset": {
      "$ref": "#/$defs/GraphicsPreset",
      "description": "`default`, `performance` or `quality`."
    }
  },
  "required": [
    "preset"
  ],
  "title": "GraphicsPresetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.graphics\_preset\` returns: the preset and the settings it stands for.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` display_quality ` | [` PresetQuality `](#output-json-schema-type-presetquality) | Yes |  |  |
| ` enabled ` | ` boolean ` | Yes | Ambient occlusion on or off. |  |
| ` preset ` | [` GraphicsPreset `](#output-json-schema-type-graphicspreset) | Yes |  |  |
| ` supersampling ` | ` number ` | Yes | The supersampling factor: 2 for Quality, else 1. | format: ` "double" ` |
| ` supersampling_adaptive ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type GraphicsPreset

` string `

A graphics preset. enum: ` ["default", "performance", "quality"] `


#### Output JSON Schema type PresetQuality

` string `

The tessellation a graphics preset asks for. enum: ` ["fine", "normal"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "GraphicsPreset": {
      "description": "A graphics preset.",
      "enum": [
        "default",
        "performance",
        "quality"
      ],
      "type": "string"
    },
    "PresetQuality": {
      "description": "The tessellation a graphics preset asks for.",
      "enum": [
        "fine",
        "normal"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.graphics_preset` returns: the preset and the settings it stands for.",
  "properties": {
    "display_quality": {
      "$ref": "#/$defs/PresetQuality"
    },
    "enabled": {
      "description": "Ambient occlusion on or off.",
      "type": "boolean"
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
    "preset": {
      "$ref": "#/$defs/GraphicsPreset"
    },
    "supersampling": {
      "description": "The supersampling factor: 2 for Quality, else 1.",
      "format": "double",
      "type": "number"
    },
    "supersampling_adaptive": {
      "type": "boolean"
    }
  },
  "required": [
    "preset",
    "enabled",
    "display_quality",
    "supersampling",
    "supersampling_adaptive"
  ],
  "title": "GraphicsPresetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
preset: default|performance|quality → preset, enabled, display_quality, supersampling, supersampling_adaptive; Default: AO, Normal, no SSAA; Quality: AO, Fine, adaptive 2x SSAA; Performance: no AO, Normal, no SSAA
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "view.graphics_preset",
  "label": "Graphics Preset",
  "panel": "",
  "params": "preset: default|performance|quality → preset, enabled, display_quality, supersampling, supersampling_adaptive; Default: AO, Normal, no SSAA; Quality: AO, Fine, adaptive 2x SSAA; Performance: no AO, Normal, no SSAA",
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
| 0.73.0 | metadata changed | input: modified, output: modified |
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
