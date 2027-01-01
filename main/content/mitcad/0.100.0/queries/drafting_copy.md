{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_copy",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_copy.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_copy.json)

2D drafting \> The command line's clipboard \> \`drafting\_copy\`

## Native reference text

#### `drafting_copy`

```json
{"query": "drafting_copy", "drawing": "D1", "sheet": 0,
 "handles": ["2A", "2B"], "base": [0, 0]}
```

- `drawing`: by id or name; `sheet` (from 0) its paper space, left out
  the model space. `handles`: the entities to copy, each in that space.
  `base`: the base point; left out, the lower left corner of their
  extents.
- Answer: `drawing`, `clip` (as above) and `left_out`.


#### 2D drafting > The command line's clipboard > `drafting_paste`

- `drawing`, `sheet`: the space pasted into, as `drafting_copy`'s.
  `clip`: a clip. `at`: where its base point goes; left out, at the base
  point itself.

#### 2D drafting > Sketch interop > `drafting_to_sketch`

- `clip`: as `drafting_copy`, the command line's `clipboard` or a
  `sketch_fragment`'s `clip` gives it.
