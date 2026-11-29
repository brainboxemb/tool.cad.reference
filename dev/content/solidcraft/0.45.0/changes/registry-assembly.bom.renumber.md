{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "assembly.bom.renumber — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-assembly.bom.renumber.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.bom.renumber.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bom",
  "id": "assembly.bom.renumber",
  "label": "Renumber Items",
  "panel": "",
  "params": "component?, levels?, group_by?, group_children?, show_purchased_contents?, show_suppressed_parts?: the view, as assembly.bom takes them; start?: 1; step?: 1 (whole numbers, 1 to 999999); order?: list (default: by part number, as an unnumbered view lists) | item (in item-number order, closing the gaps). Numbers every row from start by step, each level on its own (in all levels, within its parent); locked rows keep their numbers and the others skip them; rows that are gone are forgotten. Saves the view's numbers, with these list options: after it, a row added takes the highest number at its level + 1 and a row removed leaves a gap until the next renumber. One undo step → the view as assembly.bom gives it",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
