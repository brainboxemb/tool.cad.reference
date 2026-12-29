{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "assembly.clash_review.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-assembly.clash_review.list.html"
}

**Added** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.clash_review.list.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "assembly.clash_review.list",
  "label": "List Clash Decisions",
  "panel": "",
  "params": "→ decisions: [{a, b: {body? | occurrence?, name, found}, state: accepted | to_fix | open, reason?}] (the intended contacts as accepted ones, then the others, in the order saved; a side the design no longer has is found: false and matches nothing), check? {clearance, min_volume, tolerance, …, findings} (the last saved check)",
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
