{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "cam_setups",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/cam_setups.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/cam_setups.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_setups` | | `setups`: each setup's fields (`visible` always) with `operations` (each with its `state`), `work` (`{origin, x, y, z}` in model coordinates, `stock_min`, `stock_max`, `bodies_top`, `safe_z` in work coordinates; or `{error}`) and `effective_dialect`; `machines`: `[{id, name, controller, tools}]` |

## CAM: setups, operations and machines

- **Eye** (`visible`, default true; the file writes it only when false):
  the setup's toolpaths drawn in the view, the Browser's eye, kept in the
  design. `cam_setup_edit` with `{"visible"}` alone is one undo step
  named as a body's eye (`Hide Setup 1`, `Show Setup 1`), checks nothing
  else and marks no toolpath out of date; `cam_setups` reports it on
  every setup.

## CAM: turning on a lathe

- **A lathe setup:** the work Z is the spindle axis, `wcs.z` an axis or
  a cylindrical face (the design's Z through the middle of the bodies
  when left out), pointing away from the chuck; the work zero on the axis
  at the part's face (or at the Z of `wcs.origin`'s point); `stock`
  `around_bodies` is a bar: `side` on the radius, `top` in front of the
  face, `bottom` behind the back; or a stock `body`. `lathe`
  `{"stock_bore" (a diameter: a tube or a drilled hole), "change_diameter",
  "change_z" (the tool change position; 50 mm clear of the stock when
  left out), "program_number" (O1000), "chuck_gap" (how far the jaws are
  behind the stock's back, for the lathe check)}`, cleared by null.
  `cam_setups` gives such a setup `"turning": true` and its `work` with
  `turning` `{part, stock_back, change}`: the turned profile (outside and
  bore as chains `{x, z, bulge}`, x a radius) and the stock.
