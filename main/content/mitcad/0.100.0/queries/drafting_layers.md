{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_layers",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_layers.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_layers.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_layers\`

## Native reference text

#### `drafting_layers`

```json
{"query": "drafting_layers", "drawing": "D1", "view": 3}
```

- `layers` (layer `0` first, then by name): `handle`, `name`, `color`,
  `color_name` (`Red` … `White`, `Color 30`, `#rrggbb`), `rgb`,
  `linetype` (its name), `lineweight`, `lineweight_name` (`0.35 mm`,
  `Default`), `on`, `frozen`, `locked`, `plot`, `description`,
  `current`; with `view` (a model space viewport) also
  `viewport_frozen`.
- `current` (its name), `isolated`, `previous` (Layer Previous steps),
  `linetypes` (`handle`, `name`, `description`, `pattern`, `elements`:
  a complex line type's shapes and texts), `library`
  (the library's names not loaded), `lineweights` (-3 and the 24
  standard weights), `ltscale`, `celtscale`, `lineweights_shown`.


#### 2D drafting > Layers, line types and the Properties palette > `drafting_load_linetype`

- Loads line types of the drawing's library by name (the ISO set for a
  metric drawing, the imperial set for inches and feet; `drafting_layers`
  lists those not loaded); one already loaded stays. Answer: `drawing`,
  `linetypes` (handles).

## 2D drafting: defaults of new entities

`drafting_layers` (above) answers them too: **`variables`**, `CLAYER`,
`CECOLOR`, `CELTYPE`, `CELTSCALE`, `CELWEIGHT`, `CETRANSPARENCY`,
`TEXTSTYLE`, `TEXTSIZE`, `DIMSTYLE` and `CPLOTSTYLE` by name, each value
as the Variable command shows it, **`new_rgb`**: the color a new
entity is drawn in (`#rrggbb`; by layer, the current layer's), and
**`new_color`**: the current color as an entity's `color` is (256 by
layer, 0 by block, an index or `"#rrggbb"`).
