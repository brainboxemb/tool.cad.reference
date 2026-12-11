{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.hdr.inspect",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.hdr.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.hdr.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.hdr.inspect.json)

## Input JSON Schema

Read an HDR file and check it: its size in pixels, its byte count, its SHA-256 and the colour primaries it declares. Nothing is saved, and the design doesn't change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The HDR file, in a folder the session may read: 1 to 4096 bytes, without control characters. At most 16 MiB. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read an HDR file and check it: its size in pixels, its byte count, its SHA-256 and the colour\nprimaries it declares. Nothing is saved, and the design doesn't change.",
  "properties": {
    "path": {
      "description": "The HDR file, in a folder the session may read: 1 to 4096 bytes, without control\ncharacters. At most 16 MiB.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "HdrInspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.hdr.inspect\` returns: the file's \[\`HdrSourceInfo\`\] at the top level.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` encoded_bytes ` | ` integer ` | Yes | The file's size in bytes. | minimum: ` 0 `; format: ` "uint64" ` |
| ` height ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` primaries ` | ` array \| null ` | Yes | The colour primaries the file declares (Rx, Ry, Gx, Gy, Bx, By, Wx, Wy); \`null\` when it declares none. | minItems: ` 8 `; maxItems: ` 8 ` |
| ` sha256 ` | ` string ` | Yes | Its SHA-256: 64 lowercase hex digits. |  |
| ` width ` | ` integer ` | Yes | Its size in pixels. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` primaries `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.hdr.inspect` returns: the file's [`HdrSourceInfo`] at the top level.",
  "properties": {
    "encoded_bytes": {
      "description": "The file's size in bytes.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "height": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "primaries": {
      "description": "The colour primaries the file declares (Rx, Ry, Gx, Gy, Bx, By, Wx, Wy); `null` when it\ndeclares none.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 8,
      "minItems": 8,
      "type": [
        "array",
        "null"
      ]
    },
    "sha256": {
      "description": "Its SHA-256: 64 lowercase hex digits.",
      "type": "string"
    },
    "width": {
      "description": "Its size in pixels.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sha256",
    "width",
    "height",
    "encoded_bytes",
    "primaries"
  ],
  "title": "HdrInspected",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: scoped Radiance HDR file; validates the complete bounded source and returns sha256, width, height, encoded_bytes and primaries without saving or rendering
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "render.hdr.inspect",
  "label": "Inspect HDR Source",
  "panel": "",
  "params": "path: scoped Radiance HDR file; validates the complete bounded source and returns sha256, width, height, encoded_bytes and primaries without saving or rendering",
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
| [0.57.0](../../0.57.0/commands/render.hdr.inspect.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.hdr.inspect.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.hdr.inspect.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.hdr.inspect.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.hdr.inspect.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.hdr.inspect.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.hdr.inspect.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.hdr.inspect.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.hdr.inspect.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.hdr.inspect.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.hdr.inspect.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
