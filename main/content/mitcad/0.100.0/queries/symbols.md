{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "symbols",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/symbols.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/symbols.json)

The Symbol Library \> \`symbols\` query

## Native reference text

### `symbols` query

Lists and searches the libraries.

```json
{"query": "symbols", "text": "relay coil", "libraries": ["my", "mitcad"],
 "limit": 10}
```

- `text`: every word must be found in the name, the group or the search
  words (any case); the best match first. Left out, every symbol, those of
  `used` first. `libraries`: all three when left out. `used`: the symbols
  used last (`library:id`), the last first. `shown`: other texts the MitCad
  library's names and groups are shown as, by the English text, found too.
  `limit`: the most symbols listed.
- Answer: `libraries` (`library`, `title`, `count`, `groups`, `read_only`,
  `problems`: what could not be read, in words), `found` (how many the
  search found) and `symbols` (`library`, `id`, `version`, `name`, `group`,
  `words`, `size`, `recent`: its place in `used`, null for none, and
  `attributes`: `tag`, `prompt`, `default`).


### Drawing sketches > Editing overlays of a drawing sketch

The `drawing_sketch` query also answers what an open sketch's editing
overlays draw, in sheet millimetres. Everything is mapped
through the view's map and the sketch's turn point by point, so it lies
right at every view scale and turn:

- `marks`, in the same form as the `constraints` of `drafting_view`
  ([2D drafting](drafting.md)): `symbols` (each active constraint's
  `kind` as the sketch names it, beside each item it holds: a point,
  a line's or an arc's middle, a circle's rim at 45°; a coincidence at its
  point only; `state` `redundant` or `conflicting`), `dynamic` (each
  active dimension: `constraint` and `name` its id, `kind`, `expression`
  the driving value as written or what a driven one measures, `text` its
  label, `driven`, `text_at` where its value was placed, and `shape`:
  `linear {a, b, angle}` for lengths and distances, `angular {center,
  start, sweep, reach}` for angles, arc lengths and arc angles, `round
  {center, radius, diameter}` for radii and diameters; other kinds are
  not drawn), `fully_constrained` (the outlines of the sketch's own fully
  constrained curves, flat `x0, y0, x1, y1, …`), `fully`, `groups` and
  `unmet` (1 when the sketch does not solve, with no marks).

## The Symbol Library

Results: `symbol.add` gives `library`, `id`, `version`, `name`, `group`,
`words`, `size`, `base`, `replaced` and `left_out`; `symbol.place` in a
drawing `drawing`, `handle`, `block`, `view_scale` (the scale of the view
beside it on a sheet, at which a True Size symbol is drawn) and `symbol`, in
a sketch the sketch edit's with `block`, `instance`, `left_out` and
`symbol`; `symbol.update` `updated` (false when it was up to date) and
`symbol`, in a sketch also `lost` (constraints and dimensions on geometry
the new form no longer has) and `left_out`; `symbol.edit` `symbols`;
`symbol.delete` `deleted`; `symbol.copy` and `symbol.import` `added`,
`replaced` and `skipped`; `symbol.export` `exported` and `path`.
