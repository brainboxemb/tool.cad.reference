{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "assembly_projection_sources",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/assembly_projection_sources.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/assembly_projection_sources.json)

Geometry of other components \> Assembly projections and Freeze Projection

## Upstream example (not replay-verified)

```json
{
  "query": "assembly_projection_sources",
  "requests": [
    {
      "body": "F2.b0",
      "component": "C2",
      "design": "/designs/part.mitcad",
      "direction": [
        0,
        0,
        1
      ],
      "edited": "O1",
      "index": 0,
      "occurrence": "O2",
      "sketch": "F3",
      "source": "F2:end_b"
    }
  ]
}
```

## Native reference text

Geometry of other components > Assembly projections and Freeze Projection

| Query | Fields | Answer |
|---|---|---|
| `assembly_projection_sources` | `requests` (the `requests` of `assembly_projections`); `check_names` (default false; a repair: the placements must have the names they had) | (query of the assembly's document) `sources`, for each request in its order: `sketch`, `index`, `curves` in the design's coordinates (`{"line": …}`, `{"conic": …}`, `{"point": …}`, as `Curve3` serializes), `transform`, or `problem` in words: the linked component or its placement gone, the design not linked there any more, the placement, body, face or edge gone, a circular reference (below); with `check_names` also placements of other names |

### Geometry of other components > Assembly projections and Freeze Projection

```json
{"cmd": "sketch.project", "sketch": "F4", "source": "F1:import(3)", "body": "F1.b0",
 "occurrence": "O5", "linked": true, "assembly_link": true}
{"cmd": "sketch.freeze_projection", "sketch": "F4", "entities": ["c7"]}
{"query": "assembly_projections", "base": "/designs", "design": "/designs/part.mitcad"}
{"query": "assembly_projection_sources", "requests": […], "check_names": false}
{"cmd": "update_assembly_projections", "assembly": "holder.mitcad",
 "file": "/designs/holder.mitcad", "sources": […], "repair": false}
```

An update goes in three steps: the design's `assembly_projections` query
says what each projection needs; the assembly's document answers it with
`assembly_projection_sources`; the design takes the answer with
`update_assembly_projections`.

| Command | Fields | Result |
|---|---|---|
| `update_assembly_projections` | `assembly` (the assembly's path as the projections record it); `file` (the file the assembly's document was read from; with `repair`, the file that takes its place); `sources` (the `sources` of `assembly_projection_sources`); `repair` (default false); `base` (optional: the design's folder; left out, the design file's) | (command of the design) `updated` (sketches), `messages`, `label`, `kept`; one undo step `Update Assembly Projections`, none when nothing moved |
| `sketch.freeze_projection` | `sketch`; `entities` (curves and points of the projections, `c<n>`, `p<n>`) | the sketch edit's report with `frozen`, `linked` and `assembly` (how many of each went); one undo step `Freeze Projection in <sketch>`, which Undo takes back |

#### Geometry of other components > Assembly projections and Freeze Projection > Circular references through other designs

They are refused at Link to Assembly (`linking this geometry would make a
circular reference: it is made from this design through another design of
the assembly …`) and not given by `assembly_projection_sources`
(`problem`: `the projected geometry is made from this design through
another design of the assembly: a circular reference cannot be updated`):

- a placement of the design inside a design the assembly links with its
  components (that design's file read for which of its components the body
  is);

- a design linked as one set of bodies that links the design;

- a design whose own assembly projections have, in the same sense, a source
  made from the design (A projects from B, whose geometry follows a
  projection of A).
