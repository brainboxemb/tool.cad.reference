{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "assembly.clash_review.save_check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-assembly.clash_review.save_check.html"
}

**Added** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.clash_review.save_check.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "assembly.clash_review.save_check",
  "label": "Save Clash Check",
  "panel": "",
  "params": "clearance?, min_volume?, tolerance?, skip_within?, envelopes?, ignore_thread_engagement?: as inspect.clearance takes them (default: the last saved check's, else inspect.clearance's) → check {clearance, min_volume, tolerance, skip_within?, envelopes?, ignore_thread_engagement?, configuration?, findings: how many are saved}, counts {new, changed, open, to_fix, accepted, fixed, not_checked} (how the design compared with the check saved before). Checks every solid body and saves the overlaps and gaps found, at most 10000, as what later checks are compared with. A decided pair keeps the values it was decided on, so a changed one stays changed until it is decided again; a finding that could not be checked is kept as it was; a fixed one is taken out, its decision stays. One undo step",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
