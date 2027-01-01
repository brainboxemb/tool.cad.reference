{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawing_link_distance",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drawing_link_distance.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drawing_link_distance.json)

Leaders and offsets between a sheet's views \> \`drawing\_link\_distance\` query

## Native reference text

### `drawing_link_distance` query

```json
{"query": "drawing_link_distance", "drawing": "D1", "link": 1, "text": "12'6\""}
{"query": "drawing_link_distance", "drawing": "D1", "sheet": 0,
 "first": {"view": 2, "entity": "2A", "point": [0, 0]},
 "second": {"view": 1, "at": [120, 140]}, "axis": "x"}
```

An offset's distance as the space it is measured in writes it, and one
typed as it is read there: of an offset of the drawing
(`link`: the distance it holds), or of one to be made (`first`, `second`
and `axis` as `add_drawing_link` takes them: the distance there is now).
Changes nothing. Answer:

- `distance`: in the offset's own measure, as the commands take it (the
  drafting's unit from a plan, the model's millimetres from a design view,
  paper millimetres from the sheet);
- `shown`: written so that it can be typed again: from a plan in the
  drawing's drafting unit and length format (`12'-6"`), from a design view
  in the design's length unit and Length Display, from the sheet as
  decimals of the drawing's Paper Units, else the sheet's Units, else the
  design's;
- `unit`: the unit a plain number is typed in there (`inches`,
  `millimeters`, …);
- `typed`, with `text`: the distance typed, in the same measure as
  `distance`; `null` for a text that is no length. Read as the drafting
  commands read a length: a number or a fraction in that unit, or feet and
  inches in any (`12'6"`, `1'-6 1/2"`, `6"`), signed.

Refused for a leader, which has no distance, and where a point is not
found.


## Leaders and offsets between a sheet's views

An offset's **distance** is a length of its first point's space: the
drafting's unit at its model space view's scale (at 1:10 a plan's
1000 mm is 100 mm on paper), the model's millimetres at a design view's
scale, paper millimetres on the sheet; signed, from the first point to
the second along the axis. Changing the first view's scale changes the
paper distance; the second view follows. `drawing_link_distance` writes
and reads it in the units and format of that space.
