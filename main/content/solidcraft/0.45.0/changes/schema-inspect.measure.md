{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "inspect.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-inspect.measure.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/inspect.measure.md)

[Current command](../commands/inspect.measure.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/BodyFailure/properties/faces/description ` | `` "`inspect.measure` only, for a sheet metal body: its hole-corrected count, which has\nnothing to correct." `` | `` "The counts known of a body that could not be measured, where a reply has them\n(`inspect.measure` has none)." `` |
| ` /$defs/BodyFigures/properties/faces/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/MeasuredItems/properties/closest_exact ` | See value pair 3 | See value pair 3 |
| ` /$defs/MeasuredItems/properties/closest_note ` | **Not present** | `` {"description": "Two items: why the closest distance is approximate (`closest_exact` false).", "type": ["string", "null"]} `` |

#### Value pair 2: ` /$defs/BodyFigures/properties/faces/description `

**0.43.0**

```json
"Faces, with split pieces of one analytic surface counted once (a sheet metal body's in\n`inspect.measure`: with its round holes counted as the design shows them)."
```

**0.45.0**

```json
"Faces, with split pieces of one analytic surface counted once. These, the edges and the\nvertices count the body's stored B-rep: a sheet metal body's perforation holes, which its\nvolume, area and centre of mass leave out, are not in it and are not counted."
```

#### Value pair 3: ` /$defs/MeasuredItems/properties/closest_exact `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "Two items: `false` when the closest distance between edges, faces or vertices of a solid\nor surface body is approximate, measured on the display mesh because the kernel's exact\nsolve gave no answer for them (`closest_note` says why). Absent where it is exact, and for\nmesh bodies, whose triangles are their geometry.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
