{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "derive",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/derive.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/derive.json)

Geometry of other components \> derive

## Native reference text

### derive

```json
{"type": "derive", "bodies": ["F12.b0"], "links": {"F12.b0": {"source": "O3/O5"}}}
```

Copies of bodies of other components as new bodies of the feature's
component (`Derive<n>`, mitcad#324): each body is read in its own component
at the derive's point of the timeline and moved into the derive's
coordinates by the placements there (`links`: one occurrence link per body
of another component, as a combine's `tool_links`; a body without one is
the derive's own component's), so a copy follows when its source changes
or its occurrence moves. The sources stay where they are. The copies are
the bodies `<derive>.b<j>` in the order listed, their faces named
`<derive>:inst1(<name>)`. A body is listed once; a link for a body that is
not listed, and an empty list, are refused. Paste New and moves of
occurrences carry the links like a combine's (Paste New of a component that
holds the source's occurrence links the copy to its own copy of it).

The `.f3d` import brings a design's derived bodies in so: each body's
document is imported from its own file like the other documents the design
refers to ([Components of other documents](commands.md#components-of-other-documents)),
placed as a hidden occurrence of a component filled with its copy, where
the derive puts the body (the source design's placement of the body's
occurrence seen from the deriving design's placement there), and the
derive copies the body from it; `report.designs[0].components` then lists
the documents among `references` as for occurrences.
