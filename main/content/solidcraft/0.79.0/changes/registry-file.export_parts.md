{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "file.export_parts — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-file.export_parts.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/file.export_parts.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_parts",
  "label": "Export Each Part as STEP",
  "panel": "",
  "params": "folder: where the files go (made when missing); name?: the file name without extension (default \"{part_number}_rev{revision}\"; {component}, {design} and the part properties in braces stand for their values); components?: [ids or names] (default: every part); overwrite?: bool (default false: refused when a file is already there); dry_run?: bool (default false; true writes nothing and gives the same list) → one STEP file for each part the bill of materials counts as normal or inseparable, once however often it is placed, in the part's own coordinates and with its part number and revision. A normal part's file has its own bodies (the parts placed in it have files of their own), an inseparable one's everything placed inside it. Nothing is written when a part has no value for a property its file name uses, or when two parts get one file name (overwrite doesn't change that): the error names them, and a dry run lists them as problems. Never opens a dialog and leaves the design as it is. → folder, dry_run, files: [{component, name, part_number?, revision?, quantity, path, bytes?}], skipped: [{component, name, reason}] (purchased and reference parts, components without bodies or with mesh bodies only, and the design's own bodies), problems?, warnings?",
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
