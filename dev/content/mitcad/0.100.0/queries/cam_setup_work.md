{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_setup_work",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_setup_work.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_setup_work.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "changes": {
    "machine": "mill"
  },
  "query": "cam_setup_work"
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_setup_work` | `setup` (id or name; a new setup when left out), `changes` (the fields of `cam_setup_add` / `cam_setup_edit`) | `work`: the work that setup would have with those fields, as `cam_setups` gives it (`{error}` where a setup kept with them cannot be machined: a bar shorter than the part, no spindle axis), or `{error, refused: true}` with the reason the fields would be refused; the design is unchanged (the setup panel draws its work zero from it and warns with the `error`); with `patterns` in the `changes` also `patterns`, the rows `cam_setups` would give them ([Toolpath patterns](#toolpath-patterns)) |

### CAM: setups, operations and machines > Work coordinates

- `cam_setups`' and `cam_setup_work`'s `work` gives `model_min` /
  `model_max` (work coordinates) where there are bodies. The Setup
  panel's Work Zero *Box point* shows both boxes' points as dots in the
  view (Show Points: both, the stock's or the model's); a click takes one
  (`InputDef::onToggle`).

### CAM: toolpath patterns and Sort by Tool > Toolpath patterns

- `cam_setups` gives each pattern's values as they come to now: `count` (all
  its copies), `counts` (along each direction), `spacings` and `directions`
  (work X and Y), or round an axis its `center` and `angle`, and `copies`
  (`{number, shift}` as cut, with `turn`, the degrees it is turned about the
  work zero before the shift, when it is turned), or its `error`; and a
  `warning` when the stock of two copies overlaps, each turned with its copy
  (not refused). `cam_setup_work` with `patterns` in its `changes` gives
  their rows the same way as `patterns` without changing the design;
  `cam_simulate` / `cam_playback` / `cam_timeline` rows and
  places, and the machine and run-alone findings, carry `copy` for a
  pattern's operations (a place may name one: `until: {operation, move,
  copy}`).

## CAM: the stock is a material of the design

A setup's `stock_material` (`cam_setup_add`, `cam_setup_edit`,
`cam_setup_work`) is one of

`cam_setup_work` answers both for the fields asked, before anything is
changed; without `setup` and `stock_material` they are what a new setup
starts with. A warning stops nothing.
