{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "weld.import_points — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-weld.import_points.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.import_points.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "weld.import_points",
  "label": "Import Weld Points",
  "panel": "",
  "params": "text?|path?: the CSV (header row; columns by name: x_mm, y_mm, z_mm, diameter_mm, and optionally external_id, top_sheet, sheets separated by `;`); coordinates: top_face (required: each point lies on the outer face of its top sheet, design coordinates, mm); duplicate_distance?: mm (default 0.05); partial?: bool (default false: one failing row imports nothing); system?: the system the ids belong to → imported: [{row, external_id?, id, number}], failed: [{row, field?, reason}]; one resistance spot weld (process 21) a row, each built once before anything is saved, one undo step",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
