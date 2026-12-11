{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.library.preview",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.library.preview.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.library.preview.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.library.preview.json)

## Input JSON Schema

Preview a hash-checked bundled source. Surface previews are original base-colour PNGs; HDR previews are fixed-exposure equirectangular PNGs from the actual source, not CAD renders.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The exact surface or HDR id (\`SURF-…\` or \`HDR-…\`) from \`render.library.list\`. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Preview a hash-checked bundled source. Surface previews are original base-colour PNGs;\nHDR previews are fixed-exposure equirectangular PNGs from the actual source, not CAD renders.",
  "properties": {
    "id": {
      "description": "The exact surface or HDR id (`SURF-…` or `HDR-…`) from `render.library.list`.",
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "title": "LibraryPreviewParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.preview\` returns: a surface map or a bounded HDR source panorama.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` array ` of (` integer `) | Yes | The PNG file's bytes, each 0 to 255. |  |
| ` document_changed ` | ` boolean ` | Yes | Always false. |  |
| ` fidelity ` | ` string ` | Yes | Identifies an authored base-colour source map or a fixed-exposure HDR source panorama. |  |
| ` id ` | ` string ` | Yes | The selected library resource's id. |  |
| ` mime ` | ` string ` | Yes | Always \`image/png\`. |  |
| ` sha256 ` | ` string ` | Yes | The picture's SHA-256, in hex. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bytes `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.library.preview` returns: a surface map or a bounded HDR source panorama.",
  "properties": {
    "bytes": {
      "description": "The PNG file's bytes, each 0 to 255.",
      "items": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "document_changed": {
      "description": "Always false.",
      "type": "boolean"
    },
    "fidelity": {
      "description": "Identifies an authored base-colour source map or a fixed-exposure HDR source panorama.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The selected library resource's id.",
      "type": "string"
    },
    "mime": {
      "description": "Always `image/png`.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sha256": {
      "description": "The picture's SHA-256, in hex.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "mime",
    "sha256",
    "bytes",
    "fidelity",
    "document_changed"
  ],
  "title": "LibraryPreview",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: SURF-*. Returns bounded hash-verified original base-color PNG bytes and source-map fidelity label, not a rendered material thumbnail. No external paths, rendering or document edits.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.library.preview",
  "label": "Inspect Render Library Source",
  "panel": "",
  "params": "id: SURF-*. Returns bounded hash-verified original base-color PNG bytes and source-map fidelity label, not a rendered material thumbnail. No external paths, rendering or document edits.",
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
| 0.61.0 (current) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/render.library.preview.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.library.preview.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.library.preview.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.library.preview.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.library.preview.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.library.preview.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.library.preview.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.library.preview.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.library.preview.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.library.preview.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.library.preview.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
