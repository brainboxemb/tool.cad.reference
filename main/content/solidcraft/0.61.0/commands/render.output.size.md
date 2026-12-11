{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.output.size",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.output.size.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.output.size.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.output.size.json)

## Input JSON Schema

\`render.output.size\`: the Render workspace's output-size draft. The command answers with what it was given, so this one type describes the call and the answer, as \[\`ResultIndex\`\] does for the retained-result commands. The range is what the command accepts and refuses; it is stated here for the caller, and the handler keeps its own message for a size outside it, in both parameter-check modes, because the check does not read ranges.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` height ` | ` integer ` | Yes | Output height in pixels, 1..16384, with the same limits as the width. | minimum: ` 1 `; maximum: ` 16384 `; format: ` "uint32" ` |
| ` width ` | ` integer ` | Yes | Output width in pixels, 1..16384. The UI separately limits new choices to 8192 per side and 33554432 output pixels; the command itself accepts the wider range. | minimum: ` 1 `; maximum: ` 16384 `; format: ` "uint32" ` |
| ` custom ` | ` boolean ` | No | The size was typed rather than chosen from the listed sizes. Default: false; an answer leaves the key out unless it is true. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`render.output.size`: the Render workspace's output-size draft. The command answers with what it\nwas given, so this one type describes the call and the answer, as [`ResultIndex`] does for the\nretained-result commands. The range is what the command accepts and refuses; it is stated here for\nthe caller, and the handler keeps its own message for a size outside it, in both parameter-check\nmodes, because the check does not read ranges.",
  "properties": {
    "custom": {
      "description": "The size was typed rather than chosen from the listed sizes. Default: false; an answer leaves\nthe key out unless it is true.",
      "type": "boolean"
    },
    "height": {
      "description": "Output height in pixels, 1..16384, with the same limits as the width.",
      "format": "uint32",
      "maximum": 16384,
      "minimum": 1,
      "type": "integer"
    },
    "width": {
      "description": "Output width in pixels, 1..16384. The UI separately limits new choices to 8192 per side and\n33554432 output pixels; the command itself accepts the wider range.",
      "format": "uint32",
      "maximum": 16384,
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "width",
    "height"
  ],
  "title": "OutputSize",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`render.output.size\`: the Render workspace's output-size draft. The command answers with what it was given, so this one type describes the call and the answer, as \[\`ResultIndex\`\] does for the retained-result commands. The range is what the command accepts and refuses; it is stated here for the caller, and the handler keeps its own message for a size outside it, in both parameter-check modes, because the check does not read ranges.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` height ` | ` integer ` | Yes | Output height in pixels, 1..16384, with the same limits as the width. | minimum: ` 1 `; maximum: ` 16384 `; format: ` "uint32" ` |
| ` width ` | ` integer ` | Yes | Output width in pixels, 1..16384. The UI separately limits new choices to 8192 per side and 33554432 output pixels; the command itself accepts the wider range. | minimum: ` 1 `; maximum: ` 16384 `; format: ` "uint32" ` |
| ` custom ` | ` boolean ` | No | The size was typed rather than chosen from the listed sizes. Default: false; an answer leaves the key out unless it is true. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`render.output.size`: the Render workspace's output-size draft. The command answers with what it\nwas given, so this one type describes the call and the answer, as [`ResultIndex`] does for the\nretained-result commands. The range is what the command accepts and refuses; it is stated here for\nthe caller, and the handler keeps its own message for a size outside it, in both parameter-check\nmodes, because the check does not read ranges.",
  "properties": {
    "custom": {
      "description": "The size was typed rather than chosen from the listed sizes. Default: false; an answer leaves\nthe key out unless it is true.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "height": {
      "description": "Output height in pixels, 1..16384, with the same limits as the width.",
      "format": "uint32",
      "maximum": 16384,
      "minimum": 1,
      "type": "integer"
    },
    "width": {
      "description": "Output width in pixels, 1..16384. The UI separately limits new choices to 8192 per side and\n33554432 output pixels; the command itself accepts the wider range.",
      "format": "uint32",
      "maximum": 16384,
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "width",
    "height"
  ],
  "title": "OutputSize",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
width, height: 1..16384; custom?: bool. Validated Render output draft request; headless echo only, no design edits or job. The UI separately limits new selections to 8192 per side, 33554432 output pixels and the selected rendering profile.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "render.output.size",
  "label": "Set Render Output Size",
  "panel": "",
  "params": "width, height: 1..16384; custom?: bool. Validated Render output draft request; headless echo only, no design edits or job. The UI separately limits new selections to 8192 per side, 33554432 output pixels and the selected rendering profile.",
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
| [0.57.0](../../0.57.0/commands/render.output.size.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.output.size.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.output.size.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.output.size.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.output.size.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.output.size.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.output.size.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.output.size.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.output.size.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.output.size.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.output.size.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
