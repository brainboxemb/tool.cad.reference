{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "assembly.bom.item.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-assembly.bom.item.set.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.bom.item.set.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bom",
  "id": "assembly.bom.item.set",
  "label": "Change Item Number",
  "panel": "",
  "params": "component?, levels?, group_by?, group_children?, show_purchased_contents?, show_suppressed_parts?: the view, as assembly.bom takes them; row: the row's item as the view shows it now (\"3\", or \"1.2\" under row 1); item?: 1 to 999999 (a number another row has is allowed: both are marked duplicate); locked?: true|false (a renumber keeps a locked number). A view not numbered yet is numbered first, every row keeping the number it shows. One undo step → the view as assembly.bom gives it, with duplicates: [item numbers used twice at the row's level]",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
