{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "body.mass — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-body.mass.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/body.mass.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/include/default ` | **Not present** | ` null ` |
| ` /properties/include/description ` | See value pair 2 | See value pair 2 |
| ` /properties/include/type ` | ` "boolean" ` | ` ["boolean", "null"] ` |
| ` /properties/mass ` | See value pair 4 | See value pair 4 |
| ` /required ` | ` ["include"] ` | **Not present** |

#### Value pair 2: ` /properties/include/description `

**0.74.0**

```json
"`false` leaves the bodies out of the mass: they add no mass, centre of mass or inertia to\nphysical properties, the bill of materials' weight or a physics export, and are still\ndrawn and exported as geometry. `true` counts them again."
```

**0.75.0**

```json
"`false` leaves the bodies out of the mass: they add no mass, centre of mass or inertia to\nphysical properties, the bill of materials' weight or a physics export, and are still\ndrawn and exported as geometry. `true` counts them again. Give this, `mass` or both."
```

#### Value pair 4: ` /properties/mass `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "default": null,
  "description": "The mass the body weighs, in kg, in place of its volume times its material's density, in\nphysical properties, the bill of materials, the joint tools and every export: its centre\nof mass stays its shape's and its inertia scales with the mass; it keeps its material and\nlook. One `body` only; `null` takes the given mass off (any bodies), so it weighs what its\nmaterial says again. Above 0, at most 1e9. A body of a linked design has the mass given in\nthat design until this command sets the body here.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/mass ` | **Not present** | ` {"description": "The mass the body is now given, in kg; left out when it weighs what its material says.", "format": "double", "type": ["number", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
