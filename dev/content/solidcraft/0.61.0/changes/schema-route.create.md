{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "route.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-route.create.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.create.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/RouteAnchorParam/properties/direction ` | See value pair 1 | See value pair 1 |
| ` /$defs/RouteAnchorParam/properties/slides ` | See value pair 2 | See value pair 2 |
| ` /properties/cut_length ` | See value pair 3 | See value pair 3 |
| ` /properties/lengths ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/RouteAnchorParam/properties/direction `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "The direction the cable must have at this anchor, travelling from the route's first\nanchor towards its last (a clip's or gland's axis), as a world direction where the\nanchor's point is read (`route.create` and `route.edit`: as shown; `route.check`: where\nthe parts are placed, as Motion Trace reads the point); any length above 0. It turns\nwith the part. Read only for a route with\n`lengths`. Default: the cable takes whatever direction bends it least.",
  "items": {
    "format": "double",
    "type": "number"
  },
  "maxItems": 3,
  "minItems": 3,
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 2: ` /$defs/RouteAnchorParam/properties/slides `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": false,
  "description": "Whether the cable slides through this anchor (a ring or guide) instead of being tied\nthere, so length can move between the spans on either side. Only a corner between two\nspans can slide. Read only for a route with `lengths`. Default: tied.",
  "type": "boolean"
}
```

#### Value pair 3: ` /properties/cut_length `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "The length the cable is cut to, in mm: shared out over the spans as laid at the pose\nshown (each its anchors' distance, and the spare in proportion to those distances), and\nsaved as `lengths`. Give this or `lengths`, not both.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

#### Value pair 4: ` /properties/lengths `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "The cable's length on each span, in mm: one a span, each at least its anchors'\ndistance. With it, `route.check` solves the shape the cable takes. Give this or\n`cut_length`, not both. Default: none (the route is a path).",
  "items": {
    "format": "double",
    "type": "number"
  },
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
