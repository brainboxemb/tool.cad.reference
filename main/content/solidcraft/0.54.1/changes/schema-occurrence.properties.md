{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "occurrence.properties — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-occurrence.properties.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/occurrence.properties.md)

[Current command](../commands/occurrence.properties.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/TotalProperties/properties/inertia_omitted_bodies ` | **Not present** | ` {"description": "The closed bodies whose inertia is unknown; omitted when there are none.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/TotalProperties/properties/partial_inertia_g_mm2 ` | See value pair 2 | See value pair 2 |
| ` /properties/bodies/description ` | **Not present** | `` "The bodies measured. A body that could not be measured (a degenerate or zero-volume\nbody: \"nonpositive mass or volume\") is not listed: `unmeasured_bodies` and `warnings`\nname it." `` |
| ` /properties/unmeasured_bodies ` | **Not present** | `` {"description": "The bodies left out of every figure because the kernel could not measure them (not\ncounted in `total.open_bodies_skipped`). Omitted when there are none.", "items": {"type": "string"}, "type": "array"} `` |
| ` /properties/warnings ` | **Not present** | ` {"description": "What was left out and why, one line per body that could not be measured. Omitted when\nevery body measured.", "items": {"type": "string"}, "type": "array"} ` |

#### Value pair 2: ` /$defs/TotalProperties/properties/partial_inertia_g_mm2 `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "Present only when `inertia_g_mm2` is null because some closed bodies' meshes do not close\n(`inertia_omitted_bodies` names them): the tensor of the closed bodies whose inertia is\nknown, in world axes (g·mm²), about the same point as `inertia_g_mm2` would be (the centre\nof mass of ALL the closed bodies, the omitted ones included). The full tensor is this one\nplus the omitted bodies' own terms about that point. Never a substitute for the inertia.",
  "items": {
    "items": {
      "format": "double",
      "type": "number"
    },
    "maxItems": 3,
    "minItems": 3,
    "type": "array"
  },
  "maxItems": 3,
  "minItems": 3,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
