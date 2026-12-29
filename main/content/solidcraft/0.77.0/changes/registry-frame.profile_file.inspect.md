{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "frame.profile_file.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/registry-frame.profile_file.inspect.html"
}

**Added** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.profile_file.inspect.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "frame.profile_file.inspect",
  "label": "Inspect Profile File",
  "panel": "",
  "params": "path? | text?: a DXF drawing or SolidCraft design/part file (.dxf, .sc, .scprt, .scasm, .solidcraft, .json); file_name?: display name when giving text; format?: dxf|solidcraft; units?: file|mm|in|cm (DXF unit mode, default file); layers?: [layer names] (DXF layer filter). Returns file_name, format, detected_unit_mm, layers, and sketches with their selectable enclosed areas (index, area, width, height, min, max, holes, depth). Does not modify the design.",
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
