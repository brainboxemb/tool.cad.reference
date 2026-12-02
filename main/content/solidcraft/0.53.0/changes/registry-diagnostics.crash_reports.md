{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "diagnostics.crash_reports — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-diagnostics.crash_reports.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/diagnostics.crash_reports.md)

[Current command](../commands/diagnostics.crash_reports.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.52.0**

```json
"limit?: number (default 20). Lists this computer's crash reports, newest first: {dir, reports: [{id, kind, time, message, command, count, version, path, replayable}]}. kind: command_panic | panic | kernel_panic_recovered | unclean_exit. Read one with diagnostics.crash_report; reproduce it with `solidcraft-cli crashes replay <id>`"
```

**0.53.0**

```json
"limit?: number (default 20). Lists this computer's crash reports, newest first: {dir, reports: [{id, kind, time, message, command, count, version, path, replayable}]}. kind: command_panic | panic | kernel_panic_recovered | unclean_exit | device_lost | device_lost_recovered (a lost graphics device replaced in the same session, with its renderer). Read one with diagnostics.crash_report; reproduce it with `solidcraft-cli crashes replay <id>`"
```

Native metadata comparison only; runtime compatibility is not verified.
