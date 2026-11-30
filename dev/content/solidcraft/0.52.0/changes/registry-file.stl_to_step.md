{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "file.stl_to_step — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-file.stl_to_step.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/file.stl_to_step.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.stl_to_step",
  "label": "Convert STL to STEP",
  "panel": "",
  "params": "input: STL (.stl) file path; output: STEP (.step or .stp) file path; units?: mm|cm|m|in|ft (default mm); tolerance?: length expression (default 0.05 mm); → {input, path, bytes, format, converted_bodies}: converts the STL in a temporary design, leaving the open design unchanged",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
