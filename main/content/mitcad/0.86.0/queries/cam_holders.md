{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_holders",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_holders.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_holders.json)

CAM: a turning tool's insert and holder

## Native reference text

CAM: a turning tool's insert and holder

| Query | Fields | Result |
|---|---|---|
| `cam_holders` | `name` (optional) | The holder library (docs/cam.md "The holder library"): `{holders, tapers, systems, max_gauge_length}`: the common holders, each `{name, taper, system, kind ("collet_chuck", "drill_chuck"), gauge_length, grips: [min, max], nose_length, profile}` (`profile`: the revolved outline, `[r, h]` mm from the holder's nose up to the gauge line, starting and ending on the axis), the tapers `{name, flange_diameter, flange_height, systems: [{name, min_gauge_length}]}` and the nose systems `{name, kind, nose_diameter, nose_length, grips}`. With `name` (`BT40-ER32-70`, any spelling): `{holder}`, the holder it makes; refused in words when the library cannot make it ("A BT40 ER32 holder needs a gauge length of 63.5 to 400 mm.") or the name is not written as taper, system and gauge length. `cam_tool_put` keeps such a name as the library writes it and refuses one the library cannot make ("Tool 1: The holder library has no ER50 on BT30: …"); any other holder name is kept as given. `own` (TL6b): the holders of the user's own saved from bodies, the design's then the user's library's not in it, each `{name, id, gauge_length, diameter, in_design, library ("design" or "user"), path}`; `own_folder`: the user's library's holders folder (`cam/holders`, made when the first is saved; null without a user library); with `name` one of them is given first (`{holder: {name, profile, gauge_length, own: true}}`, the name case and spaces free) |
