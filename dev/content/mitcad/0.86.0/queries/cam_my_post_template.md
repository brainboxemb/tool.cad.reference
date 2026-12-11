{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_my_post_template",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_my_post_template.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_my_post_template.json)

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
| `cam_holder_save` | `body`, `name`, `deviation` (optional), `replace` (optional) | `{id, name, path, gauge_length, diameter, replaced}` (TL6b): the body saved as a holder of the user's own to `cam/holders/<id>.json` of the user's library (`format: mitcad-cam-holder`: name, gauge length, outline and the body's mesh as `cam_holder_from_body` makes them; the mesh `{vertices, triangles}` packed as a point cloud's points are, base64 of little-endian f32 `x, y, h` and u32 corners), the id made from the name. A holder of that name (case and spaces free) is replaced only with `replace`; refused in words otherwise. The design is unchanged; a tool whose holder names it (`cam_tool_put`, a machine from a library) brings a copy into the design (`cam.holders`), which it then uses before the library's |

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

## CAM: Haas mills on the classic control and an example machine

- The dialect cannot be copied into a post of your own
  (`cam_my_post_template` refuses it as it refuses a dialect that writes
  more than such a post holds).

## CAM: the next tool selected ahead of its change

A milling setup's post settings (`cam_setup_add`, `cam_setup_edit`:
`post`) take `preload_next_tool` (a boolean; left out: the dialect's
default, and left out of the saved setup until given). With it on, a
tool change by the machine's controller (`tool_changer` `controller`)
is followed, after the tool length offset when one is written, by the
next different tool of the program in the posted order, its T word on a
line of its own, so that a carousel gets it ready while this tool cuts:

- A post of your own (`cam_my_post_template`, `cam_my_post_put`): a
  milling post's `preload` lines (`{tool}`, `{name}`, `{name_q}`,
  `{length}`, `{diameter}` of the next tool; left out of the post when
  empty). A new copy of LinuxCNC has `["T{tool}"]` and writes as the
  dialect; the other copies and LinuxCNC copies saved before have none,
  write what they wrote and refuse `true` ("This post has no command for
  selecting the next tool ahead of its change."). The post editor's
  *Next tool* row (`camMyPostPreload`) edits it.
