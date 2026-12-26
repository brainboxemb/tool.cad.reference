{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "diagnostics.validation — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-diagnostics.validation.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/diagnostics.validation.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"mode?: each_step | each_feature | off (default: leave it). When the kernel's full check runs on the features computed from now on: after every sweep, boolean and blend (each_step), once on the bodies each feature makes or changes (each_feature, the default; a body it refuses still fails its feature, with the check's reason), or never (off, experimental). Results already there stand until their features are computed again (timeline.compute_all). The app's preference of the same name sets it. prove?: bool (default false: check the bodies now, proving the faces built with Certify Geometry off first). Returns {mode, previous, proved?: {bodies, proved, checked, unchecked, not_proved}}"
```

**0.73.0**

```json
"mode?: each_step | each_feature | off (default: leave it). When the kernel's full check runs on the features computed from now on: after every sweep, boolean and blend (each_step), once on the bodies each feature makes or changes (each_feature, the default; a body it refuses still fails its feature, with the check's reason), or never (off, experimental). Results already there stand until their features are computed again (timeline.compute_all). The app's preference of the same name sets it. prove?: bool (default false: check the bodies now, proving the faces built with Certify Geometry off first, and finding bodies two of whose faces cross: an edge that runs through the inside of a face). Returns {mode, previous, proved?: {bodies, proved, checked, unchecked, not_proved}, crossings?: [{body, edge, face, at}]}"
```

Native metadata comparison only; runtime compatibility is not verified.
