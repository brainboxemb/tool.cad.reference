{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "cam_toolpaths",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/cam_toolpaths.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/cam_toolpaths.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_toolpaths` | `setup`, `operations` (ids; all when left out) | `{setup, work, operations: [{id, name, state, toolpath: {moves: [{kind: rapid \| line \| arc, to, feed, center, ccw}]}, tool, spindle_rpm, cut_length, duration, bounds, error}], findings}`: computed now, in work coordinates (`work` places them in the model); `findings` the machine check's (`{message, operation, at}`) when the setup has `placement` and every operation computed |

## CAM: turning on a lathe

- **`cam_generate`, `cam_toolpaths`:** as for milling, `"turning": true`;
  a toolpath's `toolpath.moves` lie in the section's plane in work
  coordinates (`[x, 0, z]`, x a radius, arcs as short lines, feeds per
  revolution) for the view, `turn_path` the moves as computed (`[x, z]`,
  arcs about `center` with `cw`, threading moves with their `lead`, and
  the `cycle` a post may write). The lathe check (`findings`, when the
  setup has its `placement`: its Z is the work zero's machine Z) finds
  the station not on the turret, a spindle speed or limit beyond the
  spindle, a feed (per revolution times the speed) beyond `max_feed`, the
  travel, the zones and the chuck.
