{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.graphics_preset — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-view.graphics_preset.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.graphics_preset.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "preset: performance\|quality → preset, enabled, display_quality, supersampling, supersampling_adaptive; Quality: AO, Fine, adaptive 2x SSAA; Performance: no AO, Normal, no SSAA" ` | ` "preset: default\|performance\|quality → preset, enabled, display_quality, supersampling, supersampling_adaptive; Default: AO, Normal, no SSAA; Quality: AO, Fine, adaptive 2x SSAA; Performance: no AO, Normal, no SSAA" ` |
| ` ribbon ` | **Not present** | ` [] ` |

Native metadata comparison only; runtime compatibility is not verified.
