{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.render_select",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.render_select.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.render_select.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.render_select.json)

Render selection

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` oneOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### oneOf variant 1

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` string ` | Yes |  | enum: ` ["nothing", "environment", "lighting", "output", "wear", "sampling", "effects", "check"] ` |
| ` id ` | ` null ` | No |  |  |


### oneOf variant 2

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | A nonblank identity, at most 1024 UTF-8 bytes. | minLength: ` 1 `; maxLength: ` 1024 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` kind ` | ` string ` | Yes |  | enum: ` ["light", "shot"] ` |



### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "oneOf": [
    {
      "additionalProperties": false,
      "properties": {
        "id": {
          "type": "null"
        },
        "kind": {
          "enum": [
            "nothing",
            "environment",
            "lighting",
            "output",
            "wear",
            "sampling",
            "effects",
            "check"
          ],
          "type": "string"
        }
      },
      "required": [
        "kind"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "id": {
          "description": "A nonblank identity, at most 1024 UTF-8 bytes.",
          "maxLength": 1024,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        },
        "kind": {
          "enum": [
            "light",
            "shot"
          ],
          "type": "string"
        }
      },
      "required": [
        "kind",
        "id"
      ],
      "type": "object"
    }
  ],
  "title": "RenderSelect"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` oneOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### oneOf variant 1

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` string ` | Yes |  | enum: ` ["nothing", "environment", "lighting", "output", "wear", "sampling", "effects", "check"] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` id ` | ` null ` | No |  |  |


### oneOf variant 2

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | A nonblank identity, at most 1024 UTF-8 bytes. | minLength: ` 1 `; maxLength: ` 1024 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` kind ` | ` string ` | Yes |  | enum: ` ["light", "shot"] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |



### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "oneOf": [
    {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "null"
        },
        "kind": {
          "enum": [
            "nothing",
            "environment",
            "lighting",
            "output",
            "wear",
            "sampling",
            "effects",
            "check"
          ],
          "type": "string"
        }
      },
      "required": [
        "kind"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "A nonblank identity, at most 1024 UTF-8 bytes.",
          "maxLength": 1024,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        },
        "kind": {
          "enum": [
            "light",
            "shot"
          ],
          "type": "string"
        }
      },
      "required": [
        "kind",
        "id"
      ],
      "type": "object"
    }
  ],
  "title": "RenderSelect"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
kind: nothing|environment|lighting|light|shot|output|wear|sampling|effects|check; id?: bounded nonempty string for light/shot → validated transient Browser focus; never edits the design or opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "view.render_select",
  "label": "Render selection",
  "panel": "",
  "params": "kind: nothing|environment|lighting|light|shot|output|wear|sampling|effects|check; id?: bounded nonempty string for light/shot → validated transient Browser focus; never edits the design or opens a dialog",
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
| [0.57.0](../../0.57.0/commands/view.render_select.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.render_select.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.render_select.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.render_select.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.render_select.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.render_select.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.render_select.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.render_select.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.render_select.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.render_select.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.render_select.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
