{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "solid.box — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-solid.box.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/solid.box.md)

[Current command](../commands/solid.box.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/height/description ` | ` "Size along Z." ` | ` "Size along the world Z axis." ` |
| ` /properties/length/description ` | ` "Size along X." ` | ` "Size along the world X axis." ` |
| ` /properties/width/description ` | ` "Size along Y." ` | ` "Size along the world Y axis." ` |

#### Value pair 1: ` /description `

**0.52.0**

```json
"Add a box primitive."
```

**0.53.0**

```json
"Add a box primitive. Its corner or centre and its sizes are in world coordinates, also while a\nmoved component is active: the box goes into that component. In a component turned by other\nthan quarter turns its sizes lie along the component's own axes; without `corner` or `center`\nit sits at the component's origin, along its axes."
```

Native metadata comparison only; runtime compatibility is not verified.
