{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "weld.status — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-weld.status.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.status.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.status",
  "label": "Weld Status",
  "panel": "",
  "params": "id?: one weld's identity (else every weld) → welds: [{id, number, status: built|no_longer_fits|lost|ambiguous|failed|suppressed, why?, size?, fits_mm?, part?, faces?}], each weld found again by its picks' names on the parts as they are now; nothing saved",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
