{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.export_face_dxf — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-file.export_face_dxf.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/file.export_face_dxf.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_face_dxf",
  "label": "Export Face as DXF",
  "panel": "",
  "params": "body: its name; point: [x, y, z] on a flat face of it, in mm; path?: .dxf file to write (else the DXF text is returned) → {path | dxf, entities}: the face's outline and holes at 1:1 in mm, as seen from outside the body, with lines, arcs, circles, ellipses and splines written as themselves. The drawing's 0,0 is the model origin seen square to the face. Flat faces of solid bodies only; the design is not changed",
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
