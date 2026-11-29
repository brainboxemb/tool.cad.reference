{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "document.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-document.inspect.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/document.inspect.md)

[Current command](../commands/document.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/BodyFailure/properties/faces/description ` | `` "`inspect.measure` only, for a sheet metal body: its hole-corrected count, which has\nnothing to correct." `` | `` "The counts known of a body that could not be measured, where a reply has them\n(`inspect.measure` has none)." `` |
| ` /$defs/BodyFigures/properties/faces/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/DocumentSketch/properties/dof/description ` | ` "Its remaining degrees of freedom (0: fully constrained)." ` | ` "Its remaining degrees of freedom (0: fully constrained), its drawn 3D curves' included." ` |
| ` /$defs/DocumentSketch/properties/wires_ok ` | **Not present** | ` {"description": "Whether its 3D constraints hold (true when it has none, #10608).", "type": "boolean"} ` |
| ` /$defs/DocumentSketch/required ` | ` ["id", "name", "dof", "status", "curves", "profiles", "visible"] ` | ` ["id", "name", "dof", "status", "wires_ok", "curves", "profiles", "visible"] ` |
| ` /$defs/GeometryDefect ` | See value pair 6 | See value pair 6 |
| ` /properties/defects ` | **Not present** | ` {"description": "What imports found wrong with the geometry of the parts they brought in, as the Browser\nmarks it; left out when nothing is.", "items": {"$ref": "#/$defs/GeometryDefect"}, "type": "array"} ` |

#### Value pair 2: ` /$defs/BodyFigures/properties/faces/description `

**0.43.0**

```json
"Faces, with split pieces of one analytic surface counted once (a sheet metal body's in\n`inspect.measure`: with its round holes counted as the design shows them)."
```

**0.45.0**

```json
"Faces, with split pieces of one analytic surface counted once. These, the edges and the\nvertices count the body's stored B-rep: a sheet metal body's perforation holes, which its\nvolume, area and centre of mass leave out, are not in it and are not counted."
```

#### Value pair 6: ` /$defs/GeometryDefect `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "What an import found wrong with a part's geometry: on the body made of the part, or, for a\npart that was not imported, on the component that would have held it.",
  "properties": {
    "body": {
      "description": "The body made of the part; absent for a part that was not imported.",
      "type": [
        "string",
        "null"
      ]
    },
    "component": {
      "description": "The component (id) that holds a part that was not imported, or the nearest one above it\nthat the import made.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "detail": {
      "description": "The import's note, in its own words.",
      "type": "string"
    },
    "kind": {
      "description": "What kind of problem: `imported_as_surfaces`, `face_left_out`, `open_body`,\n`faces_not_shown`, `needs_repair`, `repaired`, `not_imported` or `refused`.",
      "type": "string"
    }
  },
  "required": [
    "kind",
    "detail"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
