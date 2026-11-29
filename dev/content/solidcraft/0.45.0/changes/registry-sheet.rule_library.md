{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sheet.rule_library — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-sheet.rule_library.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/sheet.rule_library.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sheet_rules",
  "id": "sheet.rule_library",
  "label": "Sheet Metal Standard Library",
  "panel": "",
  "params": "material? → the standard library: common materials in standard gauges, each with its thickness (expression and mm), the gauge's chart, the material's hardness for the generic K-factor chart, its published minimum inside radius where there is one, and the ids of the published tables they come from (sources). The working radius is the tooling's. sheet.manage_rules {name, material, gauge} makes a rule of one",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
