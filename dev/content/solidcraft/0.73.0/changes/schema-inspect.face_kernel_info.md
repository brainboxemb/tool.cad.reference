{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.face_kernel_info — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.face_kernel_info.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.face_kernel_info.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/KernelFeatureTime/properties/ms/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/KernelFeatureTime/properties/ms/description `

**0.61.0**

```json
"How long its last build took (ms). A design opened from a file keeps the times it was saved\nwith until the feature is built again; `null` when the feature has no result."
```

**0.73.0**

```json
"How long its last build took (ms); `null` when that is not known: the feature has no result,\nor the design was opened from a file that keeps no times (all but a model cache too large\nto hold every state) and the feature was not built since."
```

Native metadata comparison only; runtime compatibility is not verified.
