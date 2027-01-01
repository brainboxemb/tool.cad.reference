{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawing_links",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drawing_links.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drawing_links.json)

Leaders and offsets between a sheet's views \> \`drawing\_links\` query

## Native reference text

### `drawing_links` query

```json
{"query": "drawing_links", "drawing": "D1", "sheet": 0}
```

The sheet's leaders and offsets (`links`), each as it is kept (`id`,
`type`, `first`, `second`, `text`, `axis`, `distance`) with `ends` (its
two points on the sheet now, sheet millimetres, `null` for one lost),
an offset's `scale` (paper millimetres per unit of its distance),
`paper` (its distance on the paper) and `measured` (the distance there
is now, in its unit), `held` and, when it is false, `error` (why: lost,
or not holding).


## Leaders and offsets between a sheet's views

A link whose view or item is gone, hidden, or outside what its view
shows, is kept and said to be lost (`drawing_links`, the `drawing`
query's sheet warnings): nothing moves and no other item is taken. An
offset that cannot hold (its view kept in line with its parent along
that axis, or offsets that contradict one another) is said so too.

### Leaders and offsets between a sheet's views > `add_drawing_link`

- One undo step, `Add Linked Leader` or `Add Offset`; the view moved by
  the offset with it. Answer: `drawing`, `sheet`, `link` (its id, the
  drawing's own, apart from its annotations' and views') and `entry` (as
  `drawing_links` lists it).
