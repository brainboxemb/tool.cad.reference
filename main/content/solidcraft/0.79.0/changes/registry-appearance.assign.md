{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "appearance.assign — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-appearance.assign.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/appearance.assign.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"bodies?: [names]; faces?: [[x,y,z] on faces] (body?: which body, default the nearest); components?: [names or ids, or occurrence names]; appearance?: library name or stable starter.* ID (appearance.library), or in the app a look's name or entry ID in the kept local library (a name several looks share is refused) | color: \"#rrggbb\" or [r, g, b] (0–255), opacity? (0–1, default 1); entry?: a library appearance entry's id (library.entry.list), in place of the look keys: its look, copied with its receipt (library.entry.status); name?: inert copied look label (requires color, mutually exclusive with appearance); pbr?: {metallic:0..1, roughness:0.045..1, dielectric_ior:1..3} (all three required; requires color/appearance and opacity 1); a starter ID or registered starter name resolves its recipe before color overrides; omitted pbr retains that response and pbr: null explicitly clears it. Unavailable glass recipes refuse through either selector. Other custom labels with an explicit color retain legacy scalar behavior. Neither appearance nor color (or color: null): clear, so the face follows its body, the body its component, the component its material; a clear at the exact point a face look is stored at (appearance.list) takes it away even where a rebuild left that point on no face"
```

**0.79.0**

```json
"bodies?: [names]; faces?: [[x,y,z] on faces] (body?: which body, default the nearest); components?: [names or ids, or occurrence names]; appearance?: library name or stable starter.* ID (appearance.library), or in the app a look's name or entry ID in the kept local library (a name several looks share is refused) | color: \"#rrggbb\" or [r, g, b] (0–255), opacity? (0–1, default 1); entry?: a library appearance entry's id (library.entry.list), in place of the look keys: its look, copied with its receipt (library.entry.status); name?: inert copied look label (requires color, mutually exclusive with appearance); pbr?: {metallic:0..1, roughness:0.045..1, dielectric_ior:1..3} (all three required; requires color/appearance and opacity 1); a starter ID or registered starter name resolves its recipe before color overrides; omitted pbr retains that response and pbr: null explicitly clears it. Unavailable glass recipes refuse through either selector. Other custom labels with an explicit color retain legacy scalar behavior. emissive?: {color, strength: 0 (off) to 10000} (requires color/appearance): the glow of a lit surface such as an LED, saved with the look and written to GLB; the views do not draw it yet; left out, the look has no glow. Neither appearance nor color (or color: null): clear, so the face follows its body, the body its component, the component its material; a clear at the exact point a face look is stored at (appearance.list) takes it away even where a rebuild left that point on no face"
```

Native metadata comparison only; runtime compatibility is not verified.
