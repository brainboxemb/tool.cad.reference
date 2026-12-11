{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.template.import — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-drawing.template.import.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.template.import.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "open",
  "id": "drawing.template.import",
  "label": "Import Drawing Template",
  "panel": "",
  "params": "file: an .svg file, another program's sheet format; path?: the .scdwg template to write (needed unless dry_run; a .json name gets the .scdwg file beside it, with the same name); dry_run?: true to answer without writing → {path?, renamed_from?, sheet: {size_mm, standard?, orientation}, curves, texts, fields: [{name, text, cell? | property?}], skipped?: [{kind, count}], dry_run}. The file's page becomes the template's one sheet (a standard size when within 2 mm, else its own), with no SolidCraft border or title block: its line work is one sheet sketch with everything fixed, and each text a sheet note, both the sheet's format: read-only, and replaced by drawing.template.apply. A text marked as a field (data-field, or freecad:editable) fills in where it stands: named as a built-in title block cell (title, scale, drawing_number, …) it reads what the cell does, named project, description or license that drawing property (drawing.properties.set changes it), and any other keeps its text, listed with neither cell nor property. Turned text is skipped. drawing.create and drawing.template.apply take the file written. Changes nothing in the design.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
