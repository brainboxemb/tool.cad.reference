{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "diagnostics.crash_reports — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-diagnostics.crash_reports.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/diagnostics.crash_reports.md)

[Current command](../commands/diagnostics.crash_reports.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/Summary/properties/graphics_failure ` | **Not present** | `` {"default": false, "description": "The graphics failed ([`graphics_failure`]): the device was lost, the run died in a graphics\nstartup step, or the native crash was in a graphics driver.", "type": "boolean"} `` |
| ` /$defs/Summary/properties/kind/description ` | `` "`command_panic`, `panic`, `kernel_panic_recovered` or `unclean_exit`." `` | `` "`command_panic`, `panic`, `kernel_panic_recovered`, `unclean_exit` or `device_lost`." `` |
| ` /$defs/Summary/properties/renderer ` | **Not present** | `` {"description": "The renderer of the run that crashed, as it recorded it ([`set_environment`]), if it did.", "type": ["string", "null"]} `` |
| ` /$defs/Summary/required ` | ` ["id", "kind", "time", "message", "command", "count", "version", "path", "replayable"] ` | ` ["id", "kind", "time", "message", "command", "count", "version", "path", "replayable", "graphics_failure"] ` |

Native metadata comparison only; runtime compatibility is not verified.
