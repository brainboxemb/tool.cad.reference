{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "inspect.overhang.report — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-inspect.overhang.report.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.overhang.report.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.overhang.report",
  "label": "Measure Overhangs",
  "panel": "",
  "params": "body?: a placed body name (default visible bodies); direction?: X, Y, Z or [x,y,z] (default +Z); angle?: degrees from vertical (default 45); angle_tolerance_deg?: degrees added to the limit (default 0, capped with the limit at 90). Measures overhangs above the lowest point of the chosen scope, as numerical estimates from trimmed B-rep faces. Returns the area, steepest angle and its location, and lowest location for each measured face; totals cover the measured faces. Check complete and unchecked to find geometry the report could not measure.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
