{
  "referenceBackend": "solidcraft",
  "referenceCategory": "diagnostics",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "diagnostics.profile",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/diagnostics.profile.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/diagnostics.profile.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/diagnostics.profile.json)

## Input JSON Schema

What \`diagnostics.profile\` should do besides reporting.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean \| null ` | No | Start (\`true\`) or stop (\`false\`) recording, after the report is taken. | default: ` null ` |
| ` reset ` | ` boolean \| null ` | No | Forget what was recorded, after the report is taken. | default: ` null ` |
| ` top ` | ` integer \| null ` | No | How many rows to return, the most self time first (default 20; 0: all of them). | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` trace ` | ` string \| null ` | No | Write the recorded spans here as a Chrome trace-event file (chrome://tracing, Perfetto). | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `diagnostics.profile` should do besides reporting.",
  "properties": {
    "enabled": {
      "default": null,
      "description": "Start (`true`) or stop (`false`) recording, after the report is taken.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "reset": {
      "default": null,
      "description": "Forget what was recorded, after the report is taken.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "top": {
      "default": null,
      "description": "How many rows to return, the most self time first (default 20; 0: all of them).",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "trace": {
      "default": null,
      "description": "Write the recorded spans here as a Chrome trace-event file (chrome://tracing, Perfetto).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "ProfileParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the profiler recorded: the reply of \`diagnostics.profile\`, and an import's \`profile\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by_category ` | ` array ` of ([` ProfileCategory `](#output-json-schema-type-profilecategory)) | Yes | Self time per category, the most first. |  |
| ` compiled ` | ` boolean ` | Yes | The profiler is compiled into this build (the apps' \`profile\` feature). |  |
| ` dropped ` | ` integer ` | Yes | Spans left out of the trace (past its cap); they are in the rows. | minimum: ` 0 `; format: ` "uint64" ` |
| ` enabled ` | ` boolean ` | Yes | It is recording (after this call's \`enabled\`). |  |
| ` rows ` | ` array ` of ([` ProfileRow `](#output-json-schema-type-profilerow)) | Yes | The span names with the most self time, the most first. |  |
| ` rows_total ` | ` integer ` | Yes | Span names recorded (rows lists \`top\` of them). | minimum: ` 0 `; format: ` "uint" ` |
| ` spans ` | ` integer ` | Yes | Spans recorded. | minimum: ` 0 `; format: ` "uint64" ` |
| ` wall_ms ` | ` number ` | Yes | Wall time the report covers. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` trace ` | ` string \| null ` | No | Where the Chrome trace was written, when \`trace\` asked for one. |  |


### Structure: ` by_category `

- ` Array item ` — [` ProfileCategory `](#output-json-schema-type-profilecategory)

### Structure: ` rows `

- ` Array item ` — [` ProfileRow `](#output-json-schema-type-profilerow)

### Referenced types

#### Output JSON Schema type ProfileCategory

` object `

One category's share of the recorded self time.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` category ` | ` string ` | Yes | \`solidcore\` (the kernel's own calls), \`kernel\`, \`feature\`, \`doc\`, \`command\`, \`import\`, \`io\`. |  |
| ` self_ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` share ` | ` number ` | Yes | Of all recorded self time, 0–1. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ProfileRow

` object `

One span name's aggregate.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` category ` | ` string ` | Yes |  |  |
| ` count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` max_ms ` | ` number ` | Yes | Its longest single run. | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` self_ms ` | ` number ` | Yes | Its time less the time of the spans inside it. | format: ` "double" ` |
| ` total_ms ` | ` number ` | Yes | Its time, counting only its outermost occurrence on each thread's stack. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ProfileCategory": {
      "description": "One category's share of the recorded self time.",
      "properties": {
        "category": {
          "description": "`solidcore` (the kernel's own calls), `kernel`, `feature`, `doc`, `command`, `import`, `io`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "self_ms": {
          "format": "double",
          "type": "number"
        },
        "share": {
          "description": "Of all recorded self time, 0–1.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "category",
        "self_ms",
        "share"
      ],
      "type": "object"
    },
    "ProfileRow": {
      "description": "One span name's aggregate.",
      "properties": {
        "category": {
          "type": "string"
        },
        "count": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_ms": {
          "description": "Its longest single run.",
          "format": "double",
          "type": "number"
        },
        "name": {
          "type": "string"
        },
        "self_ms": {
          "description": "Its time less the time of the spans inside it.",
          "format": "double",
          "type": "number"
        },
        "total_ms": {
          "description": "Its time, counting only its outermost occurrence on each thread's stack.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "category",
        "name",
        "count",
        "total_ms",
        "self_ms",
        "max_ms"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the profiler recorded: the reply of `diagnostics.profile`, and an import's `profile`.",
  "properties": {
    "by_category": {
      "description": "Self time per category, the most first.",
      "items": {
        "$ref": "#/$defs/ProfileCategory"
      },
      "type": "array"
    },
    "compiled": {
      "description": "The profiler is compiled into this build (the apps' `profile` feature).",
      "type": "boolean"
    },
    "dropped": {
      "description": "Spans left out of the trace (past its cap); they are in the rows.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "enabled": {
      "description": "It is recording (after this call's `enabled`).",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "rows": {
      "description": "The span names with the most self time, the most first.",
      "items": {
        "$ref": "#/$defs/ProfileRow"
      },
      "type": "array"
    },
    "rows_total": {
      "description": "Span names recorded (rows lists `top` of them).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "spans": {
      "description": "Spans recorded.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "trace": {
      "description": "Where the Chrome trace was written, when `trace` asked for one.",
      "type": [
        "string",
        "null"
      ]
    },
    "wall_ms": {
      "description": "Wall time the report covers.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "compiled",
    "enabled",
    "wall_ms",
    "spans",
    "dropped",
    "by_category",
    "rows",
    "rows_total"
  ],
  "title": "ProfileReport",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
enabled?: bool (start or stop recording); reset?: bool (forget what was recorded); top?: rows (default 20, 0: all); trace?: path (write the recorded spans as a Chrome trace-event file, for chrome://tracing or Perfetto). Returns what was recorded before enabled and reset apply: {compiled, enabled, wall_ms, spans, dropped, by_category: [{category, self_ms, share}], rows: [{category, name, count, total_ms, self_ms, max_ms}], rows_total, trace?}, the rows the most self time first. Categories: solidcore (the kernel's calls), kernel, feature (one per feature computed, by its type), doc, command, import (STEP/IGES stages), io. Self time is a span's time less the spans inside it; total counts its outermost run only. Recording also starts with SOLIDCRAFT_PROFILE=1, the CLI's --profile and the app's preference; off, it costs nothing measurable. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bug_report",
  "id": "diagnostics.profile",
  "label": "Profile",
  "panel": "",
  "params": "enabled?: bool (start or stop recording); reset?: bool (forget what was recorded); top?: rows (default 20, 0: all); trace?: path (write the recorded spans as a Chrome trace-event file, for chrome://tracing or Perfetto). Returns what was recorded before enabled and reset apply: {compiled, enabled, wall_ms, spans, dropped, by_category: [{category, self_ms, share}], rows: [{category, name, count, total_ms, self_ms, max_ms}], rows_total, trace?}, the rows the most self time first. Categories: solidcore (the kernel's calls), kernel, feature (one per feature computed, by its type), doc, command, import (STEP/IGES stages), io. Self time is a span's time less the spans inside it; total counts its outermost run only. Recording also starts with SOLIDCRAFT_PROFILE=1, the CLI's --profile and the app's preference; off, it costs nothing measurable. Read-only",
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
| [0.61.0](../../0.61.0/commands/diagnostics.profile.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/diagnostics.profile.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/diagnostics.profile.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/diagnostics.profile.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/diagnostics.profile.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/diagnostics.profile.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/diagnostics.profile.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/diagnostics.profile.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/diagnostics.profile.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/diagnostics.profile.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/diagnostics.profile.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
