{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.library.preview",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.library.preview.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.library.preview.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.library.preview.json)

## Input JSON Schema

Read a library surface's original base-colour map, as PNG bytes checked against their recorded hash. This is the source picture, not a render of the material. It needs a build with the bundled render library.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The surface's id: \`SURF-\` and its number, as \`render.library.list\` gives it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read a library surface's original base-colour map, as PNG bytes checked against their\nrecorded hash. This is the source picture, not a render of the material. It needs a build\nwith the bundled render library.",
  "properties": {
    "id": {
      "description": "The surface's id: `SURF-` and its number, as `render.library.list` gives it.",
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

What \`render.library.preview\` returns: a surface's original base-colour map.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` array ` of (` integer `) | Yes | The PNG file's bytes, each 0 to 255. |  |
| ` document_changed ` | ` boolean ` | Yes | Always false. |  |
| ` fidelity ` | ` string ` | Yes | Always \`authored\_base\_color\_source\_map\_not\_a\_render\`: the source picture, not a render. |  |
| ` id ` | ` string ` | Yes | The surface's id. |  |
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
  "description": "What `render.library.preview` returns: a surface's original base-colour map.",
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
      "description": "Always `authored_base_color_source_map_not_a_render`: the source picture, not a render.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The surface's id.",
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
  "label": "Inspect Original Surface Map",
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
| [0.61.0](../../0.61.0/commands/render.library.preview.md) | metadata changed | input: modified, output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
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
