{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.cone — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-solid.cone.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.cone.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"radius | diameter, height: expr (the base circle, and the top's distance along the axis; a negative height goes the other way); top_radius? | top_diameter?: expr (the top circle; default 0: a full cone ending in an apex); base?: [x,y,z] (centre of the base circle: numbers in mm or length expressions; default: the origin); axis?: X|Y|Z|[x,y,z] (default Z); references?: as solid.cylinder's (up to two straight edges of the face it stands on with their distances, or one circle with an offset; with a numeric base only); operation?, touching?, targets?: [body], name?, body_name?"
```

**0.61.0**

```json
"radius | diameter, height: expr (the base circle, and the top's distance along the axis; a negative height goes the other way); top_radius? | top_diameter?: expr (the top circle; default 0: a full cone ending in an apex); base?: [x,y,z] (centre of the base circle: numbers in mm or length expressions; default: the origin); axis?: X|Y|Z|[x,y,z] (default Z); references?: as solid.cylinder's (up to two straight edges of the face it stands on with their distances, or one circle with an offset; with a numeric base only); operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep_removed?: bool (as solid.extrude's), targets?: [body], name?, body_name?"
```

Native metadata comparison only; runtime compatibility is not verified.
