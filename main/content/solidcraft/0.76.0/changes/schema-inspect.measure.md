{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "inspect.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-inspect.measure.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.measure.md)

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/MeasuredItems/properties/closest_exact/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/MeasuredItems/properties/closest_exact/description `

**0.75.0**

```json
"Two items: `false` when the closest distance between edges, faces, vertices or whole\nbodies of a solid or surface body is approximate, measured on the display mesh because\nthe kernel's exact solve gave no answer for them (`closest_note` says why). Absent where\nit is exact, and for mesh bodies, whose triangles are their geometry."
```

**0.76.0**

```json
"Two items: `false` when the closest distance is approximate: between edges, faces,\nvertices or whole bodies of a solid or surface body, measured on the display mesh because\nthe kernel's exact solve gave no answer for them, or between two edges, on their exact\ncurves but not proved the closest (`closest_note` says why, and how much less it could be).\nAbsent where it is exact, and for mesh bodies, whose triangles are their geometry."
```

Native metadata comparison only; runtime compatibility is not verified.
