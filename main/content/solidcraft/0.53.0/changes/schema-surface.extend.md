{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "surface.extend — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-surface.extend.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/surface.extend.md)

[Current command](../commands/surface.extend.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/up_to/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/up_to/description `

**0.52.0**

```json
"Extend up to this instead of by `distance`: `bounds`, back to the surface's own bounds (natural mode only); a face, its surface extended; a whole body, where the surface first runs into any of its faces (natural mode only); or a plane."
```

**0.53.0**

```json
"Extend up to this instead of by `distance`: `bounds`, back to the surface's own bounds (natural mode only); a face, its surface extended; a whole body, where the surface first runs into any of its faces (natural or law mode: a law strip stops there); or a plane."
```

Native metadata comparison only; runtime compatibility is not verified.
