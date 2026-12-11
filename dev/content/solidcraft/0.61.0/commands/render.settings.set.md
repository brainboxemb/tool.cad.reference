{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.settings.set",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.settings.set.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.settings.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.settings.set.json)

## Input JSON Schema

Change a render setup's fields, or make a new setup from the defaults with them; the fields left out keep their values. One undo step, none when nothing changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The setup, by name: trimmed, at most 128 bytes, with no control characters. | minLength: ` 1 `; maxLength: ` 128 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` set ` | ` object ` | Yes | The fields to change: at most 15 of the setup's fields, as \`render.settings.get\` gives them. \`job\`: \`null\` clears it, an object replaces it whole. |  |


### Structure: ` set `

- ` backend ` — ` not specified `
- ` background ` — ` not specified `
- ` camera ` — ` not specified `
- ` coats ` — ` not specified `
- ` environment_intensity ` — ` not specified `
- ` environment_rotation ` — ` not specified `
- ` exposure_ev ` — ` not specified `
- ` format ` — ` not specified `
- ` height ` — ` not specified `
- ` job ` — ` null ` \| ` object ` \| ` object ` \| ` object `: Saved render job. Use method (raster, cpu\_raytrace or gpu\_path), not the runtime integrator key. Null clears the job. See docs/render-settings.md.
    - ` anyOf 1 ` — ` null `
    - ` anyOf 2 ` — ` object `
        - ` method ` — ` enum ` (required in this object): enum: ` ["raster"] `
        - ` transparent_background ` — ` boolean `: default: ` false `
    - ` anyOf 3 ` — ` object `
        - ` method ` — ` enum ` (required in this object): enum: ` ["cpu_raytrace"] `
        - ` options ` — ` object `: CPU options; HDR lighting samples are independent of camera samples. Progressive sampling requires primary\_samples: 1.
            - ` primary_samples ` — ` integer `: Camera rays per pixel for fixed sampling. default: ` 1 `; enum: ` [1, 4, 16] `
        - ` transparent_background ` — ` boolean `: default: ` false `
    - ` anyOf 4 ` — ` object `
        - ` method ` — ` enum ` (required in this object): enum: ` ["gpu_path"] `
        - ` options ` — ` object `: Saved GPU path tracing options.
        - ` transparent_background ` — ` boolean `: default: ` false `
- ` mode ` — ` not specified `
- ` optics ` — ` not specified `
- ` stage ` — ` not specified `
- ` surfaces ` — ` not specified `
- ` width ` — ` not specified `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a render setup's fields, or make a new setup from the defaults with them; the fields\nleft out keep their values. One undo step, none when nothing changes.",
  "properties": {
    "name": {
      "description": "The setup, by name: trimmed, at most 128 bytes, with no control characters.",
      "maxLength": 128,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "set": {
      "additionalProperties": false,
      "description": "The fields to change: at most 15 of the setup's fields, as `render.settings.get` gives them. `job`: `null` clears it, an object replaces it whole.",
      "maxProperties": 15,
      "properties": {
        "backend": {},
        "background": {},
        "camera": {},
        "coats": {},
        "environment_intensity": {},
        "environment_rotation": {},
        "exposure_ev": {},
        "format": {},
        "height": {},
        "job": {
          "anyOf": [
            {
              "type": "null"
            },
            {
              "additionalProperties": false,
              "properties": {
                "method": {
                  "enum": [
                    "raster"
                  ]
                },
                "transparent_background": {
                  "default": false,
                  "type": "boolean"
                }
              },
              "required": [
                "method"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "method": {
                  "enum": [
                    "cpu_raytrace"
                  ]
                },
                "options": {
                  "description": "CPU options; HDR lighting samples are independent of camera samples. Progressive sampling requires primary_samples: 1.",
                  "properties": {
                    "primary_samples": {
                      "default": 1,
                      "description": "Camera rays per pixel for fixed sampling.",
                      "enum": [
                        1,
                        4,
                        16
                      ],
                      "type": "integer"
                    }
                  },
                  "type": "object"
                },
                "transparent_background": {
                  "default": false,
                  "type": "boolean"
                }
              },
              "required": [
                "method"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "method": {
                  "enum": [
                    "gpu_path"
                  ]
                },
                "options": {
                  "description": "Saved GPU path tracing options.",
                  "type": "object"
                },
                "transparent_background": {
                  "default": false,
                  "type": "boolean"
                }
              },
              "required": [
                "method"
              ],
              "type": "object"
            }
          ],
          "description": "Saved render job. Use method (raster, cpu_raytrace or gpu_path), not the runtime integrator key. Null clears the job. See docs/render-settings.md."
        },
        "mode": {},
        "optics": {},
        "stage": {},
        "surfaces": {},
        "width": {}
      },
      "type": "object"
    }
  },
  "required": [
    "name",
    "set"
  ],
  "title": "SetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.settings.set\` returns: the setup as saved.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` setup ` | ` object ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.settings.set` returns: the setup as saved.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "setup": {
      "additionalProperties": true,
      "type": "object"
    }
  },
  "required": [
    "name",
    "setup"
  ],
  "title": "RenderSettingsSaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: setup name, set: object of fields to replace (backend, mode, camera, width, height, format, exposure_ev, environment_rotation, environment_intensity, background, job, surfaces, optics, coats, stage). job?: typed active raster/cpu_raytrace/gpu_path configuration with optional validated embedded HDR reference; omitted preserves, null clears, object replaces the complete job. Creates from defaults and saves without a host, validates atomically, one undo step; identical edits are no-ops. See docs/render-settings.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "render.settings.set",
  "label": "Save Render Settings",
  "panel": "",
  "params": "name: setup name, set: object of fields to replace (backend, mode, camera, width, height, format, exposure_ev, environment_rotation, environment_intensity, background, job, surfaces, optics, coats, stage). job?: typed active raster/cpu_raytrace/gpu_path configuration with optional validated embedded HDR reference; omitted preserves, null clears, object replaces the complete job. Creates from defaults and saves without a host, validates atomically, one undo step; identical edits are no-ops. See docs/render-settings.md",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/render.settings.set.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.settings.set.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.settings.set.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.settings.set.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/render.settings.set.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.settings.set.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.settings.set.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.settings.set.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.settings.set.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.settings.set.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.settings.set.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
