{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "cam_my_post_template",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/cam_my_post_template.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/cam_my_post_template.json)

CAM: posts of your own and the changed lines of a repeat post

## Native reference text

CAM: posts of your own and the changed lines of a repeat post

| Query | Fields | Result |
|---|---|---|
| `cam_my_post_template` | `dialect` (a built-in dialect's id, or `my:<id>`), `name` (the copy's name; `My <label>` when left out) | `{id, controller, lathe, post}`: a built-in dialect copied as it writes today, with an id made of its name that the design does not use; a post of your own as the design keeps it. Every milling dialect is copied, MillenniumOS and Estlcam too (mitcad#2880, below). Refused: an unknown dialect ("MitCad does not write G-code for that controller.") |

## CAM: posts of your own and the changed lines of a repeat post

| Command | Fields | Result |
|---|---|---|
| `cam_my_post_put` | `id` (letters, digits, `_`, `-`), `post` (as `cam_my_post_template` gives it: `{format: "mitcad-cam-post", revision, version, name, base, milling \| turning}`) | `{controller: "my:<id>", version}`: kept in the design, replacing the post of that id; its version one up when it changed, the same when it did not; undo `Set CAM Post`. Refused in words: a post a newer MitCad saved ("This post was saved by a newer MitCad, which writes programs in ways this MitCad does not know: it refuses to post with it rather than write the program differently."), settings this MitCad does not know, a value in braces its part does not have, a character a controller does not read, a tape mark inside a line, more than 64 posts |
| `cam_my_post_delete` | `id` | `{}`; undo `Delete CAM Post`. Refused while a machine or a setup writes with it |
| `cam_post_record` | `setup` (id or name), `record` (`cam_post`'s `record`: `{dialect, units, program, choices, mitcad}`, with `text`, the program written, and `date`, `2026-12-01`) | `{}`: the program the setup's next `cam_post` compares with, replacing the earlier one (a text over 2 MB is kept by its fingerprint only); undo `Record Posted Program`. No input of the toolpaths: they stay up to date |
| `cam_my_post_from_library` | `library` (`user`, `project`), `id`, `project` (the project's folder) | `{controller}`: the library's post copied into the design as it is |
| `cam_my_post_to_library` | `id`, `library`, `project` | `{path}`: the design's post written to `cam/posts/<id>.json` of the library; the design is unchanged |

## CAM: Save as My Post for MillenniumOS and Estlcam, the editor's remaining fields

Follow-up of mitcad#2838 ("CAM: posts of your own and the changed lines
of a repeat post" above). `cam_my_post_template` copies every milling
dialect, MillenniumOS and Estlcam too: a milling post (`milling`) may
also hold, each left out of the post when not used (an earlier MitCad
reads the other copies as before and refuses these settings in words):

| Field | Meaning |
|---|---|
| `tool_table` | Lines written once per tool of the program where a line of `header` is `{tool_table}`: `{tool}`, `{name}`, `{name_q}`, `{length}`, `{diameter}`, `{radius}` (MillenniumOS: `M4000 P{tool} R{radius} S"{name_q}"`) |
| `probe` | Probing the work zero, written where a line of `header` is `{probe}` when the setup's `probe_work_zero` asks for it: `{work_offset}` (`G55`), `{work_offset_number}` (`2`). Empty: the post has no command for it, and a setup that asks is refused ("This post has no command for probing the work zero.") |
| `one_work_zero` | `true`: the controller has one work zero; a setup with another work offset than G54 is refused ("This post has one work zero, set in its controller; choose G54 as the setup's work offset.") |
| `notices_mm`, `notices_inch` | Comment texts written before the header in a program in millimeters or in inches, even with comments off (Estlcam's units to set) |
