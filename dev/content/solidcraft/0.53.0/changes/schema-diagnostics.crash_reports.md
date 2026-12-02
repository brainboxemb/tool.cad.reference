{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "diagnostics.crash_reports — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-diagnostics.crash_reports.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/diagnostics.crash_reports.md)

[Current command](../commands/diagnostics.crash_reports.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Summary/properties/kind/description ` | `` "`command_panic`, `panic`, `kernel_panic_recovered`, `unclean_exit` or `device_lost`." `` | `` "`command_panic`, `panic`, `kernel_panic_recovered`, `unclean_exit`, `device_lost` or\n`device_lost_recovered`." `` |

Native metadata comparison only; runtime compatibility is not verified.
