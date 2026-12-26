{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.graphics_preset — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-view.graphics_preset.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.graphics_preset.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/GraphicsPreset/enum ` | ` ["performance", "quality"] ` | ` ["default", "performance", "quality"] ` |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/preset/description ` | `` "`performance` or `quality`." `` | `` "`default`, `performance` or `quality`." `` |

#### Value pair 2: ` /description `

**0.61.0**

```json
"`view.graphics_preset`: one preset for ambient occlusion, tessellation and supersampling.\nQuality: ambient occlusion on, Fine, adaptive 2x supersampling. Performance: no ambient\nocclusion, Normal, no supersampling. MSAA stays independent. A display setting the app keeps;\nthe design is not changed."
```

**0.73.0**

```json
"`view.graphics_preset`: one preset for ambient occlusion, tessellation and supersampling.\nDefault: ambient occlusion on, Normal, no supersampling. Quality: ambient occlusion on, Fine, adaptive 2x supersampling. Performance: no ambient\nocclusion, Normal, no supersampling. MSAA stays independent. A display setting the app keeps;\nthe design is not changed."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/GraphicsPreset/enum ` | ` ["performance", "quality"] ` | ` ["default", "performance", "quality"] ` |
| ` /properties/supersampling/description ` | ` "The supersampling factor: 2 for Quality, 1 for Performance." ` | ` "The supersampling factor: 2 for Quality, else 1." ` |

Native metadata comparison only; runtime compatibility is not verified.
