{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "render.cancel — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-render.cancel.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/render.cancel.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/JobState/properties/options/description ` | ` "Its options, as the render crate gives them." ` | `` "Its options, as the render crate gives them. Left out for a job that takes none: a CPU\nray-traced or raster job, whose settings are in `request`." `` |
| ` /$defs/JobState/properties/options/type ` | ` "object" ` | ` ["object", "null"] ` |
| ` /$defs/JobState/required ` | ` ["job", "scene_generation", "progress", "error", "frame", "request", "resolved", "options", "textures", "preview_retention_skips"] ` | ` ["job", "scene_generation", "progress", "error", "frame", "request", "resolved", "textures", "preview_retention_skips"] ` |

Native metadata comparison only; runtime compatibility is not verified.
