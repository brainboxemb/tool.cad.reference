{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "solid.cylinder — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-solid.cylinder.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/solid.cylinder.md)

[Current command](../commands/solid.cylinder.md)

## Registry fields

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.53.0**

```json
"radius | diameter, height: expr; base?: [x,y,z] (centre of the bottom: numbers in mm or length expressions; default: the origin); axis?: X|Y|Z|[x,y,z] (default Z); references?: [{edge: [x,y,z] on a straight edge of the face it stands on, distance: expr}] (at most two, as solid.hole's: the base centre goes that far from each edge's line, in the face's plane, and follows the edges; with a numeric base only); operation?, touching?, targets?: [body], name?, body_name?"
```

**0.54.1**

```json
"radius | diameter, height: expr; base?: [x,y,z] (centre of the bottom: numbers in mm or length expressions; default: the origin); axis?: X|Y|Z|[x,y,z] (default Z); references?: [{edge: [x,y,z] on a straight edge of the face it stands on, distance: expr}] (at most two, as solid.hole's: the base centre goes that far from each edge's line, in the face's plane, and follows the edges; with a numeric base only), or [{circle: [x,y,z], offset?: [x,y]}] (as solid.hole's: on the centre of a circle or arc edge square to the axis); operation?, touching?, targets?: [body], name?, body_name?"
```

Native metadata comparison only; runtime compatibility is not verified.
