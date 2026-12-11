{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.rib — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-solid.rib.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.rib.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/symmetric ` | **Not present** | `` {"default": null, "description": "True: the wall grows to both sides of the curves (with `direction: normal`, to both sides\nof the sketch plane), each to the next face or `depth`. Default: false, one side.", "type": ["boolean", "null"]} `` |
| ` /properties/whole_curves ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/whole_curves `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "Default true: across the plane, the wall's side along its curves follows them exactly,\none face per spline or ellipse (and the far side too with a depth the part does not cut\nshort). False: both sides follow samples of the curves, as ribs saved before it keep.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
