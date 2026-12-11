{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_holder_from_body",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_holder_from_body.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_holder_from_body.json)

CAM: a turning tool's insert and holder

## Native reference text

CAM: a turning tool's insert and holder

| Query | Fields | Result |
|---|---|---|
| `cam_holder_from_body` | `body`, `deviation` (optional, mm) | `{name, gauge_length, diameter, outline, triangles}` (TL6b, Save as Holder…): the holder a body makes, modelled as it sits in the spindle (its axis on Z, the gauge line on the XY plane, the holder down along −Z; one drawn standing nose up on XY is turned over): `outline` its revolved outline below the gauge line, `[r, h]` mm up from the nose's face, starting and ending on the axis; `name` the body's. Meshed within `deviation`, else the finest of 0.01 to 0.2 mm whose mesh has at most 20,000 triangles. Refused in words when nothing is below the gauge line, it is not round about Z, or its mesh has more than 100,000 triangles. The design is unchanged |

## CAM: posts of your own and the changed lines of a repeat post

| Command | Fields | Result |
|---|---|---|
| `cam_my_post_put` | `id` (letters, digits, `_`, `-`), `post` (as `cam_my_post_template` gives it: `{format: "mitcad-cam-post", revision, version, name, base, milling \| turning}`) | `{controller: "my:<id>", version}`: kept in the design, replacing the post of that id; its version one up when it changed, the same when it did not; undo `Set CAM Post`. Refused in words: a post a newer MitCad saved ("This post was saved by a newer MitCad, which writes programs in ways this MitCad does not know: it refuses to post with it rather than write the program differently."), settings this MitCad does not know, a value in braces its part does not have, a character a controller does not read, a tape mark inside a line, more than 64 posts |
| `cam_my_post_delete` | `id` | `{}`; undo `Delete CAM Post`. Refused while a machine or a setup writes with it |
| `cam_post_record` | `setup` (id or name), `record` (`cam_post`'s `record`: `{dialect, units, program, choices, mitcad}`, with `text`, the program written, and `date`, `2026-12-01`) | `{}`: the program the setup's next `cam_post` compares with, replacing the earlier one (a text over 2 MB is kept by its fingerprint only); undo `Record Posted Program`. No input of the toolpaths: they stay up to date |
| `cam_my_post_from_library` | `library` (`user`, `project`), `id`, `project` (the project's folder) | `{controller}`: the library's post copied into the design as it is |
| `cam_my_post_to_library` | `id`, `library`, `project` | `{path}`: the design's post written to `cam/posts/<id>.json` of the library; the design is unchanged |
| `cam_holder_save` | `body`, `name`, `deviation` (optional), `replace` (optional) | `{id, name, path, gauge_length, diameter, replaced}` (TL6b): the body saved as a holder of the user's own to `cam/holders/<id>.json` of the user's library (`format: mitcad-cam-holder`: name, gauge length, outline and the body's mesh as `cam_holder_from_body` makes them; the mesh `{vertices, triangles}` packed as a point cloud's points are, base64 of little-endian f32 `x, y, h` and u32 corners), the id made from the name. A holder of that name (case and spaces free) is replaced only with `replace`; refused in words otherwise. The design is unchanged; a tool whose holder names it (`cam_tool_put`, a machine from a library) brings a copy into the design (`cam.holders`), which it then uses before the library's |
