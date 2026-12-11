{
  "referenceBackend": "solidcraft",
  "referenceCategory": "diagnostics",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "diagnostics.crash_test",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/diagnostics.crash_test.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/diagnostics.crash_test.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/diagnostics.crash_test.json)

## Input JSON Schema

Check that crash reports work, by crashing on purpose. Only when the SOLIDCRAFT\_CRASH\_TEST environment variable is set.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | [` CrashTestMode `](#input-json-schema-type-crashtestmode) | Yes | What to break. |  |


### Referenced types

#### Input JSON Schema type CrashTestMode

` "panic" ` \| ` "kernel" ` \| ` "worker" ` \| ` "worker_raw" ` \| ` "abort" `

What \`diagnostics.crash\_test\` breaks.

- ` oneOf 1 ` — ` "panic" `: An internal error in this command, caught: the design is unchanged.
- ` oneOf 2 ` — ` "kernel" `: An internal error inside the geometry kernel, caught.
- ` oneOf 3 ` — ` "worker" `: An internal error on a Rayon worker inside the geometry kernel, caught and reported with this command.
- ` oneOf 4 ` — ` "worker_raw" `: An internal error on a Rayon worker outside the kernel's guard, caught as a command panic.
- ` oneOf 5 ` — ` "abort" `: The app ends at once; the report is made at the next start.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CrashTestMode": {
      "description": "What `diagnostics.crash_test` breaks.",
      "oneOf": [
        {
          "const": "panic",
          "description": "An internal error in this command, caught: the design is unchanged.",
          "type": "string"
        },
        {
          "const": "kernel",
          "description": "An internal error inside the geometry kernel, caught.",
          "type": "string"
        },
        {
          "const": "worker",
          "description": "An internal error on a Rayon worker inside the geometry kernel, caught and reported with\nthis command.",
          "type": "string"
        },
        {
          "const": "worker_raw",
          "description": "An internal error on a Rayon worker outside the kernel's guard, caught as a command panic.",
          "type": "string"
        },
        {
          "const": "abort",
          "description": "The app ends at once; the report is made at the next start.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Check that crash reports work, by crashing on purpose. Only when the SOLIDCRAFT_CRASH_TEST\nenvironment variable is set.",
  "properties": {
    "mode": {
      "$ref": "#/$defs/CrashTestMode",
      "description": "What to break."
    }
  },
  "required": [
    "mode"
  ],
  "title": "CrashTestParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`diagnostics.crash\_test\` would return. It never succeeds: it ends in an internal error that is caught and reported (\`panic\`, \`kernel\`, \`worker\`, \`worker\_raw\`), or it ends the app (\`abort\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `diagnostics.crash_test` would return. It never succeeds: it ends in an internal error\nthat is caught and reported (`panic`, `kernel`, `worker`, `worker_raw`), or it ends the app (`abort`).",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "title": "CrashTestResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
mode: panic | kernel | worker | worker_raw | abort. Checks that crash reports work: panic = an internal error in this command (caught; the design is unchanged), kernel = one inside the geometry kernel (caught), worker / worker_raw = one on a Rayon worker, caught inside / outside the kernel's guard, abort = the app ends at once (reported at the next start). Only when the SOLIDCRAFT_CRASH_TEST environment variable is set
```

```json
{
  "disabled_reason": "set SOLIDCRAFT_CRASH_TEST to use the crash test",
  "enabled": false,
  "icon": "bug_report",
  "id": "diagnostics.crash_test",
  "label": "Crash Test",
  "panel": "",
  "params": "mode: panic | kernel | worker | worker_raw | abort. Checks that crash reports work: panic = an internal error in this command (caught; the design is unchanged), kernel = one inside the geometry kernel (caught), worker / worker_raw = one on a Rayon worker, caught inside / outside the kernel's guard, abort = the app ends at once (reported at the next start). Only when the SOLIDCRAFT_CRASH_TEST environment variable is set",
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
| [0.57.0](../../0.57.0/commands/diagnostics.crash_test.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/diagnostics.crash_test.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/diagnostics.crash_test.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/diagnostics.crash_test.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/diagnostics.crash_test.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/diagnostics.crash_test.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/diagnostics.crash_test.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/diagnostics.crash_test.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/diagnostics.crash_test.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/diagnostics.crash_test.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/diagnostics.crash_test.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
