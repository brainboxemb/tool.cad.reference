{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_cutting_calculate",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_cutting_calculate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_cutting_calculate.json)

CAM: machine libraries edited in place and tool tables

## Native reference text

CAM: machine libraries edited in place and tool tables

| Query | Fields | Result |
|---|---|---|
| `cam_cutting_calculate` | a tool's row: `tool` (as `cam_tool_put` takes it), `material`, `machine` (a design machine's id, or `{min_rpm, max_rpm, max_feed, power_kw, rigidity}`); an operation's values: `setup`, `operation` (a new one when left out), `changes` (as `cam_operation_auto` takes them), `material` (the setup's `stock_material` when left out) | `{spindle_rpm, feed, plunge_feed, stepdown, stepover, vc, chip_load, power_kw, notes, material, cut}` and for a tool `row: {material, spindle_rpm, feed, plunge_feed}` (worked out for a full-width cut, so safe in every operation using the tool: the table's chip load, never raised for a light stepover), for an operation `changes` (`cutting`, and where it has them `stepover` and the whole `depths` with `step_down`, as `cam_operation_edit` takes them). Nothing is changed. Refused in words: a tool kind or operation it does not work out (slot, dovetail and lollipop mills, thread mills, counterbores, boring heads, probes, lathe tools and turning), no material, no machine |
