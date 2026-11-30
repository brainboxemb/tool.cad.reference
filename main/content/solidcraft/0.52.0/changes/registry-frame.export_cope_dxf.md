{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "frame.export_cope_dxf — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-frame.export_cope_dxf.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.export_cope_dxf.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "dxf",
  "id": "frame.export_cope_dxf",
  "label": "Export Cope Template as DXF",
  "panel": "",
  "params": "member: retained round-tube member; end: start|end; seam?: angle expression (default 0, relative to terminal x); tolerance?: 0.001..1 mm (default 0.01, bounded flat/wrapped interpolation error); path?: DXF destination (scoped write, otherwise dxf text). 1:1 mm, outer circumference; positive station into surviving stock from original endpoint; right-hand wrap about that inward axis. Open profile with both seam copies; datum, member/end labels and 100 mm scale check. At most 65536 segments; increase tolerance if refused. Returns physical datum, profile and drawing metadata. Does not alter the design.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
