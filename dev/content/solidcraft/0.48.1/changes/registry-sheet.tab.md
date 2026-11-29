{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sheet.tab — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-sheet.tab.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/sheet.tab.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sheet_tab",
  "id": "sheet.tab",
  "label": "Tab",
  "panel": "CREATE",
  "params": "sketch?: id|name (default: active or last sketch), drawn on a flat face of a sheet (either side) or in a plane level with one; profiles? (default: all): closed profiles touching or overlapping that face's outline; exact_regions?: bool (as solid.extrude); body? (default: the sheet whose face the profile meets). The profile's area joins that panel of the same body through the sheet's thickness (no new body): it unfolds with its panel, and later flanges, hems and folds can use its edges. Refused when the profile doesn't meet the face, adds nothing, reaches into a bend zone, would overlap another panel once folded or flat or would join more than one panel, or the sheet is unfolded",
  "shortcut": null,
  "tab": "SHEET METAL"
}
```

Native metadata comparison only; runtime compatibility is not verified.
