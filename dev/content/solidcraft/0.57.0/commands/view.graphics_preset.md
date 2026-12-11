{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.graphics_preset",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.graphics_preset.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.graphics_preset.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.graphics_preset.json)

## Input JSON Schema

\`view.graphics\_preset\`: one preset for ambient occlusion, tessellation and supersampling. Quality: ambient occlusion on, Fine, adaptive 2x supersampling. Performance: no ambient occlusion, Normal, no supersampling. MSAA stays independent. A display setting the app keeps; the design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` preset ` | [` GraphicsPreset `](#input-json-schema-type-graphicspreset) | Yes | \`performance\` or \`quality\`. |  |


### Referenced types

#### Input JSON Schema type GraphicsPreset

` string `

A graphics preset. enum: ` ["performance", "quality"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "GraphicsPreset": {
      "description": "A graphics preset.",
      "enum": [
        "performance",
        "quality"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.graphics_preset`: one preset for ambient occlusion, tessellation and supersampling.\nQuality: ambient occlusion on, Fine, adaptive 2x supersampling. Performance: no ambient\nocclusion, Normal, no supersampling. MSAA stays independent. A display setting the app keeps;\nthe design is not changed.",
  "properties": {
    "preset": {
      "$ref": "#/$defs/GraphicsPreset",
      "description": "`performance` or `quality`."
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
| ` supersampling ` | ` number ` | Yes | The supersampling factor: 2 for Quality, 1 for Performance. | format: ` "double" ` |
| ` supersampling_adaptive ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type GraphicsPreset

` string `

A graphics preset. enum: ` ["performance", "quality"] `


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
      "description": "The supersampling factor: 2 for Quality, 1 for Performance.",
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
preset: performance|quality → preset, enabled, display_quality, supersampling, supersampling_adaptive; Quality: AO, Fine, adaptive 2x SSAA; Performance: no AO, Normal, no SSAA
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "view.graphics_preset",
  "label": "Graphics Preset",
  "panel": "",
  "params": "preset: performance|quality → preset, enabled, display_quality, supersampling, supersampling_adaptive; Quality: AO, Fine, adaptive 2x SSAA; Performance: no AO, Normal, no SSAA",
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
| [0.61.0](../../0.61.0/commands/view.graphics_preset.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.graphics_preset.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.graphics_preset.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.graphics_preset.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.graphics_preset.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.graphics_preset.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.graphics_preset.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.graphics_preset.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.graphics_preset.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.graphics_preset.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.graphics_preset.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
