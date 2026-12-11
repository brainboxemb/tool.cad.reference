{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.preset.apply",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.preset.apply.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.preset.apply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.preset.apply.json)

## Input JSON Schema

Fit a native studio to the visible product: its HDR environment, a ground, its light rig when it has one, and its exposure. \`render.preset.resolve\` reports what would be saved, without changing the design. \`render.preset.apply\` saves it, in one undo step, after that review. The camera, the output size, sampling, optical bindings and the design itself are kept. Needs a build with the bundled render library.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The native studio: \`NATIVE-STUDIO-\` and its number, as \`render.library.list\` with \`kind: native\_scenes\` gives it. |  |
| ` name ` | ` string ` | Yes | The render setup to fit it into, saved or new. |  |
| ` expected_revision ` | ` integer \| null ` | No | The design's revision when the caller resolved the studio, as \`render.preset.resolve\` gives it. If the design changed since, the call is refused: resolve it again. Apply needs it; resolve takes it to check the same way. Default: no check. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` replace_lighting_and_environment ` | ` boolean ` | No | Apply only: agree that the studio replaces the setup's lighting, environment and exposure. Apply refuses without it. | default: ` false ` |
| ` replace_stage ` | ` boolean ` | No | Apply only: agree that the studio replaces a stage the setup already has. Apply refuses without it when the resolved studio says \`requires\_stage\_consent\`. | default: ` false ` |
| ` set ` | ` object ` | No | Changes to the setup before the studio is fitted, as \`render.settings.set\` takes them: at most 15 of the setup's fields. The setup they make must render with the CPU or GPU path tracer. Default: none. | default: ` {} ` |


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
- ` job ` — ` not specified `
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
  "description": "Fit a native studio to the visible product: its HDR environment, a ground, its light rig\nwhen it has one, and its exposure. `render.preset.resolve` reports what would be saved,\nwithout changing the design. `render.preset.apply` saves it, in one undo step, after that\nreview. The camera, the output size, sampling, optical bindings and the design itself are\nkept. Needs a build with the bundled render library.",
  "properties": {
    "expected_revision": {
      "default": null,
      "description": "The design's revision when the caller resolved the studio, as `render.preset.resolve`\ngives it. If the design changed since, the call is refused: resolve it again. Apply needs\nit; resolve takes it to check the same way. Default: no check.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "id": {
      "description": "The native studio: `NATIVE-STUDIO-` and its number, as `render.library.list` with\n`kind: native_scenes` gives it.",
      "type": "string"
    },
    "name": {
      "description": "The render setup to fit it into, saved or new.",
      "type": "string"
    },
    "replace_lighting_and_environment": {
      "default": false,
      "description": "Apply only: agree that the studio replaces the setup's lighting, environment and exposure.\nApply refuses without it.",
      "type": "boolean"
    },
    "replace_stage": {
      "default": false,
      "description": "Apply only: agree that the studio replaces a stage the setup already has. Apply refuses\nwithout it when the resolved studio says `requires_stage_consent`.",
      "type": "boolean"
    },
    "set": {
      "additionalProperties": false,
      "default": {},
      "description": "Changes to the setup before the studio is fitted, as `render.settings.set` takes them: at most 15 of the setup's fields. The setup they make must render with the CPU or GPU path tracer. Default: none.",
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
        "job": {},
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
    "id",
    "name"
  ],
  "title": "PresetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.preset.resolve\` and \`render.preset.apply\` return: the fitted studio.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | ` string ` | Yes | How the product's clearance from the stage and lights is checked. |  |
| ` document_changed ` | ` boolean ` | Yes | Whether the design changed: always false for resolve; for apply, false when the setup already was the studio. |  |
| ` executor ` | ` string ` | Yes | \`cpu-raytrace\` or \`gpu-path\`, matching the selected setup executor. |  |
| ` id ` | ` string ` | Yes | The native studio. |  |
| ` limitations ` | ` array ` of (` string `) | Yes | The studio's limits, in sentences. |  |
| ` name ` | ` string ` | Yes | The render setup. |  |
| ` preserves ` | ` array ` of (` string `) | Yes | What it keeps. |  |
| ` replaces ` | ` array ` of (` string `) | Yes | What the studio replaces in the setup. |  |
| ` requires_lighting_consent ` | ` boolean ` | Yes | Always true: applying needs \`replace\_lighting\_and\_environment\`. |  |
| ` requires_stage_consent ` | ` boolean ` | Yes | Whether applying needs \`replace\_stage\`: the setup has a stage, or the patch gives one. |  |
| ` resource_sha256 ` | ` string ` | Yes | The SHA-256 of the studio's HDR environment. |  |
| ` revision ` | ` integer ` | Yes | The design's revision the studio was fitted at: give it to \`render.preset.apply\` as \`expected\_revision\`. | minimum: ` 0 `; format: ` "uint64" ` |
| ` rig_projection ` | ` not specified ` | Yes | How the studio's light rig was fitted, as \`render.library.studio.prepare\` reports it; \`null\` for a studio without a rig. |  |
| ` setup ` | ` not specified ` | Yes | The setup with the studio fitted, as the render settings commands give it. |  |
| ` source ` | ` object ` | Yes | The native studio's recipe, as \`render.library.describe\` gives it. |  |
| ` status ` | ` string ` | Yes | Always \`resolved\_native\_projection\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` limitations `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` preserves `

- ` Array item ` — ` string `

### Structure: ` replaces `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.preset.resolve` and `render.preset.apply` return: the fitted studio.",
  "properties": {
    "clearance": {
      "description": "How the product's clearance from the stage and lights is checked.",
      "type": "string"
    },
    "document_changed": {
      "description": "Whether the design changed: always false for resolve; for apply, false when the setup\nalready was the studio.",
      "type": "boolean"
    },
    "executor": {
      "description": "`cpu-raytrace` or `gpu-path`, matching the selected setup executor.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The native studio.",
      "type": "string"
    },
    "limitations": {
      "description": "The studio's limits, in sentences.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "name": {
      "description": "The render setup.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "preserves": {
      "description": "What it keeps.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "replaces": {
      "description": "What the studio replaces in the setup.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "requires_lighting_consent": {
      "description": "Always true: applying needs `replace_lighting_and_environment`.",
      "type": "boolean"
    },
    "requires_stage_consent": {
      "description": "Whether applying needs `replace_stage`: the setup has a stage, or the patch gives one.",
      "type": "boolean"
    },
    "resource_sha256": {
      "description": "The SHA-256 of the studio's HDR environment.",
      "type": "string"
    },
    "revision": {
      "description": "The design's revision the studio was fitted at: give it to `render.preset.apply` as\n`expected_revision`.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "rig_projection": {
      "description": "How the studio's light rig was fitted, as `render.library.studio.prepare` reports it;\n`null` for a studio without a rig."
    },
    "setup": {
      "description": "The setup with the studio fitted, as the render settings commands give it."
    },
    "source": {
      "additionalProperties": true,
      "description": "The native studio's recipe, as `render.library.describe` gives it.",
      "type": "object"
    },
    "status": {
      "description": "Always `resolved_native_projection`.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "name",
    "revision",
    "source",
    "setup",
    "resource_sha256",
    "rig_projection",
    "status",
    "document_changed",
    "executor",
    "requires_lighting_consent",
    "requires_stage_consent",
    "replaces",
    "preserves",
    "clearance",
    "limitations"
  ],
  "title": "StudioComposition",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Same reviewed input as render.preset.resolve, expected_revision required, replace_lighting_and_environment:true and replace_stage:true when an existing stage would change. Re-resolves the complete candidate and publishes one undo or no mutation; camera, optical bindings, geometry and engineering materials are preserved.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_scene",
  "id": "render.preset.apply",
  "label": "Apply Native Studio",
  "panel": "",
  "params": "Same reviewed input as render.preset.resolve, expected_revision required, replace_lighting_and_environment:true and replace_stage:true when an existing stage would change. Re-resolves the complete candidate and publishes one undo or no mutation; camera, optical bindings, geometry and engineering materials are preserved.",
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
| [0.61.0](../../0.61.0/commands/render.preset.apply.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.preset.apply.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.preset.apply.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.preset.apply.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.preset.apply.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.preset.apply.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.preset.apply.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.preset.apply.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.preset.apply.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.preset.apply.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.preset.apply.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
