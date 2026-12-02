{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.explode_text",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/sketch.explode_text.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/sketch.explode_text.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/sketch.explode_text.json)

## Native command JSON Schema

Explode Text: a text or QR code becomes plain, unconstrained sketch curves where it is laid out now, one line per straight piece of its outlines and one spline (degree 2 or 3, by its control points) per Bezier piece, the pieces of a contour sharing their end points; its frame or path curve stays. Later features' names of its pieces (regions, side faces, edges) are rewritten to the new curves; a name that cannot be mapped is a warning. Result: the editing commands' fields, made (the new curves in order), rewritten (\{uid, name\} of each feature), warnings. Its reference: model\_reference \{"command": "sketch.explode\_text"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.explode_text" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` text ` | ` string ` | Yes | The text (t\<n\>, the sketch query's texts) | pattern: ` "^t[0-9]+$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.explode_text",
    "sketch": "F1",
    "text": "t2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Explode Text: a text or QR code becomes plain, unconstrained sketch curves where it is laid out now, one line per straight piece of its outlines and one spline (degree 2 or 3, by its control points) per Bezier piece, the pieces of a contour sharing their end points; its frame or path curve stays. Later features' names of its pieces (regions, side faces, edges) are rewritten to the new curves; a name that cannot be mapped is a warning. Result: the editing commands' fields, made (the new curves in order), rewritten ({uid, name} of each feature), warnings. Its reference: model_reference {\"command\": \"sketch.explode_text\"}.",
  "examples": [
    {
      "cmd": "sketch.explode_text",
      "sketch": "F1",
      "text": "t2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.explode_text"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "text": {
      "description": "The text (t<n>, the sketch query's texts)",
      "pattern": "^t[0-9]+$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "text"
  ],
  "title": "sketch.explode_text",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.explode_text` | `text` (`t5`: a text or a QR code) | the text becomes plain, unconstrained lines and splines (degree 2 or 3) where it is laid out, the pieces of each contour sharing their end points; later features' names of its pieces rewritten to them; result `made` (the new curves), `rewritten`, `warnings`; undo step `Explode Text in Sketch1`; see [Explode Text](#texts-in-a-sketchs-dxf-and-explode-text-mitcad2163) |

Texts in a sketch's DXF and Explode Text

| Command | Fields | Result |
|---|---|---|
| `sketch.explode_text` | `sketch`, `text` (`t5`; a text or a QR code) | the editing commands' fields (`entities`: the new points and curves; `removed`: the text), `made` (the new curves in order: contour by contour, piece by piece), `rewritten` (`{"uid", "name"}` of each later feature whose names of the text's pieces were rewritten), `warnings` |

## CAM: setups, operations and machines

- **Operations:** `kind` `{"type": "facing"}`, `{"type": "contour",
  "side": "outside" | "inside" | "on"}`, `{"type": "pocket"}`, `{"type":
  "drill", "peck", "chip_break", "canned_cycle"}`, `{"type": "adaptive",
  "max_engagement"}` (mitcad#2824), `{"type":
  "rest", "from_tool", "source"}` (`source` below); `tool` the number in the setup's machine's
  library (generating refuses a cutter the kind does not take: a flat
  or bull nose end mill, Drill any; a contour with `side` `on` also an
  engraving cutter or a chamfer mill, its tip on the outlines,
  mitcad#2589); `inputs`: `{"kind": "stock"}`, `{"kind": "face", "body",
  "face"}` (a planar face level with the work plane: its loops at its
  height), `{"kind": "region", "sketch", "region"}` (a sketch profile),
  `{"kind": "edges", "body", "edges"}`, `{"kind": "curves", "sketch",
  "curves": ["c3"]}` (the sketch's curves by id; a sketch text's id is
  refused with `A CAM operation cannot follow a sketch text: Explode Text
  turns it into sketch curves to pick instead.`, any other name that is
  no curve's id with `An input of sketch curves names the sketch's curves
  by their ids, as the sketch query lists them.`, neither naming an id,
  mitcad#2588, `text_outline_2588_tests`; `sketch.explode_text` makes a
  text curves),
  `{"kind": "point", "at"}` (a hole: a point
  reference or a cylindrical face's axis), each but the stock with its
  `occurrence` (above); `depths` `{top, bottom,
  step_down}`, `heights` `{clearance, retract}`, `cutting` `{spindle_rpm,
  feed, plunge_feed}` (the tool's where left out), `stepover`,
  `stock_to_leave`, `direction` (`climb`, `conventional`), `spindle`
  (`cw`, `ccw`), `coolant` (`off`, `flood`, `mist`, `air`), `entry`
  (`{"kind": "plunge"}`, `{"kind": "ramp", "angle"}`, `{"kind": "helix",
  "radius", "angle"}`), `tabs` `{count, width, height}` (contours), `lead`
  `{radius}`, `suppressed`. **Defaults:** the top is the stock's top;
  the bottom is the parts' top for facing and a pocket face's or profile's
  height for the clearing operations. Milling Contour and Drill resolve
  an empty bottom as described below. The step down is the smaller of the
  tool's flute length and diameter (drilling: the flutes, or a diameter per
  peck); the clearance
  the setup's safe height above the stock and the retract 2 mm above the
  top. Arcs about the tool axis stay arcs (G2/G3).

## The work steps of a sketch

- **Recording.** Every `sketch.*` command whose edit makes items records
  them as one step: its `id` (`s<n>`, one more than the largest in the
  sketch), its `kind` (the command's name without `sketch.`:
  `rectangle`, `add_line`, `project`, `fillet`, `add_constraint`,
  `add_dimension`, `add_text`, `paste`, `import_svg`, …; `intersect` for
  a `sketch.project` with `section`) and the ids of the items, texts
  (`t<n>`) among them. The command's answer names it: `"step": "s3"`. A
  command that makes nothing (a drag, a new value) records none.
  `sketch.explode_text`'s new curves and points are a step
  `explode_text` (mitcad#2163).

## Texts in a sketch's DXF and Explode Text

**Explode Text.** `sketch.explode_text` replaces a text by plain sketch
curves where it is laid out now:

| Command | Fields | Result |
|---|---|---|
| `sketch.explode_text` | `sketch`, `text` (`t5`; a text or a QR code) | the editing commands' fields (`entities`: the new points and curves; `removed`: the text), `made` (the new curves in order: contour by contour, piece by piece), `rewritten` (`{"uid", "name"}` of each later feature whose names of the text's pieces were rewritten), `warnings` |

- One `line` per straight piece and one `spline` per Bézier piece (its
  control points as points). The pieces of a contour share their end
  points, so each contour stays a closed chain and the same profile
  regions come out (the same areas). The curves are unconstrained and
  not construction. A text's frame rectangle or path curve stays as it
  is. A contour whose pieces do not join (the sketch's "not closed"
  warning, mitcad#1993) is left out, with a warning.

- A text that follows a text parameter is exploded with its current
  string; the parameter stays in the design (only the text's link to it
  goes).

- One undo step `Explode Text in Sketch1` and a work step `explode_text`
  ([work steps](#the-work-steps-of-a-sketch)). The app logs `Exploded
  text t2 in Sketch1: 46 curves`.

- **Later features keep working.** The names later features use for the
  text's pieces are rewritten to the new curves' ids, as the 3D sketch
  conversion rewrites later features' paths: a profile region whose key
  names the text's contours (`r{t5.g2.c0}`, in a feature's profile of
  this sketch) takes the key of the region with the same area and centre
  after the explode; the faces, edges and vertices of the features that
  sweep the sketch's profiles take the new segments (`F3:side(t5.g2.c0)`
  becomes `F3:side(c12[c11,c13])`, `F3:end(r{t5.g2.c0})` the new region's
  cap; names in keys, a fillet's edge, the same way). A side face
  numbered `#k` among the pieces of one contour (the pieces of a split
  face are numbered in geometric order) takes the piece whose middle it
  passes nearest to, on the bodies before the explode. A face without
  `#k` means every piece: in a list (a fillet's `edges`) it becomes every
  piece's, and an edge numbered `#k` between such faces is the k-th
  piece's, in the order the old loop ran. The result's `rewritten` lists
  the features changed; the rewrite is part of the one undo step.

- A name that cannot be mapped stays as it was and is a warning, as for
  the other sketch edits that change the name of a region a later feature
  uses: `Fillet2 uses the edge E{…}, whose name changes: check it`;
  nothing is refused for it.

- Refused in words for a text that does not exist or has no outlines (a
  text of spaces).
