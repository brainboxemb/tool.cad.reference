{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "surface.loft — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-surface.loft.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.loft.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/centerline/description ` | See value pair 1 | See value pair 1 |
| ` /properties/keep_between ` | See value pair 2 | See value pair 2 |
| ` /properties/omit_construction ` | **Not present** | ` {"default": null, "description": "Default true: a construction curve is not part of a section. False lofts one, as surface\nlofts saved before it keep.", "type": ["boolean", "null"]} ` |

#### Value pair 1: ` /properties/centerline/description `

**0.73.0**

```json
"The walls follow this chain between closed planar sketch sections, as `solid.loft`'s\ncenterline: the walls of that solid loft without its two ends. Omit for rails, open or 3D\nsections, body edges, connectors or ends above g0."
```

**0.74.0**

```json
"The walls follow this chain between closed planar sketch sections, as `solid.loft`'s\ncenterline: the walls of that solid loft without its two ends. Omit for rails, open or 3D\nsections, body edges, connectors, `keep_between` or ends above g0."
```

#### Value pair 2: ` /properties/keep_between `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "default": null,
  "description": "Two section indices, counted from 0 in `sections` order, the first before the second:\nthe loft still runs through every section, shaped by all of them, but keeps only its\npart between these two, each wall cut back exactly to where they lie on it. Refused\nwhere the sections are blended through sampled points, and with a centerline. Default: the\nwhole loft.",
  "items": {
    "format": "uint",
    "minimum": 0,
    "type": "integer"
  },
  "maxItems": 2,
  "minItems": 2,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
