{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.standard — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-weld.standard.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.standard.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.standard",
  "label": "Weld Standard",
  "panel": "",
  "params": "standard?: iso2553_2019_a|iso2553_2019_b|aws_a2_4_2020, sets the design's weld symbol standard: every weld's symbol_standard is rewritten to it in one undo step, under AWS a fillet sized by its throat a taking the equal leg z = a·√2 (refused, naming the weld, when one has no symbol under it), a new weld takes it when it names none and is refused when it names another; clear?: true removes it, only in a design with no welds; neither: reads it → standard (null when none)",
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
