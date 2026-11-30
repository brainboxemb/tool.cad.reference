{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "cam_setups",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/cam_setups.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/cam_setups.json)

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
  `{"stock_bore" (a diameter: a tube or a drilled hole), "stock_diameter"
  and "stock_length" (with `around_bodies` only: a bar of
  that size, the diameter in place of `side`, the length from the stock's
  face, `top` in front of the part's face, towards the chuck in place of
  `bottom`; each margin when left out; a bar thinner than the part or
  shorter than the part and `top` is refused in words, a stock `body`
  keeps its own size), "change_diameter",
  "change_z" (the tool change position; 50 mm clear of the stock when
  left out), "program_number" (O1000), "chuck_gap" (how far the jaws are
  behind the stock's back, for the lathe check), "spun_target" (true: the
  turned profile is the bodies spun about the axis, [Turning limits and
  the spun target](#cam-turning-limits-and-the-spun-target-mitcad2629))}`,
  cleared by null.
  `cam_setups` gives such a setup `"turning": true` and its `work` with
  `turning` `{part, stock_back, change}`: the turned profile (outside and
  bore as chains `{x, z, bulge}`, x a radius) and the stock.

## CAM: the sub-spindle's body, its moving zones and a Z-only control

- **An operation on the main spindle after the sub-spindle's** (its
  first not suppressed one): `cam_generate` refuses it (`state`
  `failed`, `error` "It is on the main spindle after the sub-spindle's
  operations: move it before them.") and computes the others;
  `cam_setups` and `cam_operations` give it a `problem` with the same
  words; `cam_post` and `cam_simulate` refuse the setup with it
  ("Turn Facing 3: It is on the main spindle after …").

Tests: `core/cam/src/turning/sub_body_tests.rs` (the data kept and
refused; where the sub-spindle is as each operation cuts; the lathe check
of its chuck, its housing and a moving zone where it holds the part and
of its chuck where it waits; the exact Fanuc program of a Z-only control,
read back; the mirrored operation), `core/model-tests/cam/src/sub_body_tests.rs`
(the api: the misplaced operation at Generate, in `cam_setups` and when
posted; a moving zone in Generate's findings and the simulation; the
back's hole's C turned round for a Z-only control),
`app/tests/cam_sub_order.cpp` and the UI test
`tools/ui-cam-mill-turn-sub-test.sh` with
`app.ui-windows-cam-mill-turn-sub` and `app.ui-macos-cam-mill-turn-sub`.

## CAM: Turning limits and the spun target

**The spun target.** A lathe setup's `lathe` takes `spun_target` (true;
left out when off). The turned profile is then the bodies spun about the
spindle axis: the outside at every Z as far from the axis as any body
reaches there at any spindle angle, the bore as near as any reaches
into it (within the bore's Z), so turning leaves every feature off the
section's plane (a boss, a flat, a lug) for the live tools. The stock
`around_bodies` is sized round the spun outside. The live tools'
operations read the bodies as they are; only the turning profile
(`work.turning.part` in `cam_setups`, the turning operations, the
simulation's target) changes.
