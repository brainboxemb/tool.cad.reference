{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_holders",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_holders.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_holders.json)

CAM: tool shapes, holders, machine tables and fixtures

## Upstream example (not replay-verified)

```json
{
  "name": "BT40-ER32-70",
  "query": "cam_holders"
}
```

## Native reference text

CAM: tool shapes, holders, machine tables and fixtures

| Query | Fields | Result |
|---|---|---|
| `cam_holders` | `name` (optional), `all` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The holder library (docs/cam.md "The holder library"): `{holders, tapers, systems, max_gauge_length}`: the common holders, each `{name, taper, system, kind ("collet_chuck", "drill_chuck"), gauge_length, grips: [min, max], nose_length, profile}` (`profile`: the revolved outline, `[r, h]` mm from the holder's nose up to the gauge line, starting and ending on the axis), the tapers `{name, flange_diameter, flange_height, systems: [{name, min_gauge_length}]}` and the nose systems `{name, kind, nose_diameter, nose_length, grips}`. With `name` (`BT40-ER32-70`, any spelling): `{holder}`, the holder it makes; refused in words when the library cannot make it ("A BT40 ER32 holder needs a gauge length of 63.5 to 400 mm.") or the name is not written as taper, system and gauge length. `cam_tool_put` keeps such a name as the library writes it and refuses one the library cannot make ("Tool 1: The holder library has no ER50 on BT30: …"); any other holder name is kept as given. `own`: the holders of the user's own saved from bodies, the design's, the project's library's and the user's library's, one of a name, each `{name, id, gauge_length, diameter, in_design, library ("design", "project" or "user"), path}` (`all`: every one, a library's with `shadowed`, `revision` and its `profile`); `own_folder`: the user's library's holders folder (`cam/holders`, made when the first is saved; null without a user library); with `name` one of them is given first (`{holder: {name, profile, gauge_length, own: true}}`, the name case and spaces free) |

## CNC library items and their places

- A command or a query that takes an item by its name or id
  (`cam_fixture_insert`, `cam_template_insert`, `cam_template_plan`,
  `cam_holders` with `name`, a tool's holder, a machine's post) without
  `library` takes the project's of the name, else the user's.

- A query that lists (`cam_fixture_library`, `cam_templates`) without
  `library` lists both, the project's first; each row has its `library`,
  its `path`, its `revision` and `shadowed`, true for a user's item whose
  name the project has too. `cam_holders`' `own` leaves such a one out
  unless `all` is true; a design's holder has `source_library`, the library
  that has one of its name, and `changed`, true when that one differs.
  `cam_library` and `cam_tool_libraries` have `revision` in their rows too.
