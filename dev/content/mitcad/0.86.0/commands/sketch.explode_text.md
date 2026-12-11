{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.explode_text",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.explode_text.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.explode_text.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.explode_text.json)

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
| `sketch.explode_text` | `text` (`t5`: a text or a QR code) | the text becomes plain, unconstrained lines and splines (degree 2 or 3) where it is laid out, the pieces of each contour sharing their end points; later features' names of its pieces rewritten to them; result `made` (the new curves), `rewritten`, `warnings`; undo step `Explode Text in Sketch1`; see [Explode Text](commands-2.md#texts-in-a-sketchs-dxf-and-explode-text-mitcad2163) |

Texts in a sketch's DXF and Explode Text

| Command | Fields | Result |
|---|---|---|
| `sketch.explode_text` | `sketch`, `text` (`t5`; a text or a QR code) | the editing commands' fields (`entities`: the new points and curves; `removed`: the text), `made` (the new curves in order: contour by contour, piece by piece), `rewritten` (`{"uid", "name"}` of each later feature whose names of the text's pieces were rewritten), `warnings` |

## CAM: setups, operations and machines

- **Operations:** `kind` `{"type": "facing"}`, `{"type": "contour",
  "side": "outside" | "inside" | "on"}`, `{"type": "pocket"}`, `{"type":
  "drill", "peck", "chip_break", "canned_cycle"}`, `{"type": "adaptive",
  "max_engagement" | "optimal_load", "transition_type", "min_cutting_radius", "no_engagement_feed", "lift_height"}` (mitcad#2824), `{"type":
  "rest", "from_tool", "source"}` (`source` below), `{"type": "chamfer_2d", "side": "outside" |
  "inside", "width", "tip_offset", "clearance"}` (2D Chamfer: lengths, the Chamfer Width more
  than 0, 0.5 mm when left out; the Chamfer Tip Offset 0 or more, left out 0.5 mm for a sharp tip
  and 0 for a flat one; the Chamfer Clearance 0 or more, 0 when left out; Contour's inputs,
  `flipped_outlines`, `lead` and `tangential_extension`; no `depths.bottom`, `depths.step_down`,
  `stock_to_leave` or ramp or helix `entry`; mills only; `cam_operation_auto` gives
  `chamfer_width`, `chamfer_tip_offset` and `chamfer_clearance` with the source `set`,
  `default`, `sharp_tip` or `flat_tip`; docs/cam.md "Operations"); `tool` the number in the setup's machine's
  library (generating refuses a cutter the kind does not take: a flat
  or bull nose end mill, Drill any; a contour with `side` `on` also an
  engraving cutter or a chamfer mill, its tip on the outlines,
  mitcad#2589; a 2D Chamfer only these); `inputs`: `{"kind": "stock"}`, `{"kind": "face", "body",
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
  `stock_to_leave`, `axial_stock_to_leave` (Axial (floor) Stock
  to Leave, on Contour, Pocket, Adaptive Clearing and Rest Machining: the bottom cut
  this much higher, the floor left for a finishing pass; not below 0, and
  refused when it reaches the top; none: 0, the bottom as it is),
  `stock_contours` (Stock Contours, a Pocket's or an Adaptive
  Clearing's, true or left
  out: each picked area is cleared out to the setup's stock box where the
  part drops away beside it. Its outline is read against the setup's
  part: a stretch the part rises beside is a wall, one where it drops
  away is open. Open all round, it is the floor round bosses: the islands
  the part stands in (a hole going down is cut over) are cleared round out
  to the stock, every such area's in one; with walls and open stretches it
  is an open pocket, its open side run out past the stock by
  `extension_method`; with no open stretch an ordinary pocket. Cleared
  from the outside in: loops at the offsets from the walls and islands,
  the farthest first, cut off a millimetre and the tool's radius outside
  the stock and joined round that edge; every depth starts with a plunge
  in the air outside the stock, the tool staying down between loops
  through what is cut, the walls last. Adaptive Clearing clears the
  same areas from outside in by its fronts: the material is the area
  inside the stock box, the tool's center may go out to a millimetre and
  its radius past it, and the fronts grow in from where the tool is clear
  of the stock (no helix; the entry a plunge there whatever `entry`
  says), so every depth starts in the air outside the stock; where it
  goes up between fronts it comes down on ground already cut at that
  depth, and the finished toolpath is checked for it (refused with "Stock
  Contours: the tool would come down onto uncut stock in this area. Clear
  it with a Pocket instead." otherwise, the place shown); finishing loops wholly clear of the
  stock are left out; refused too where the area falls apart inside the
  stock box. Refused with the boss areas at
  different heights and no bottom, with no boss nor wall at all, where the
  part stands above the bottom inside an open area but its islands, and
  where an extension runs back into the pocket, crosses its walls or the
  other end's), `extension_method` (Extension Method, with
  `stock_contours`: `tangent` (left out) runs the open side's ends on
  along the walls' ends, `closest_boundary` straight to the nearest side of
  the stock, `parallel` square to the open side), `stock_offset`
  (Stock Offset, a length, with `stock_contours`: how much
  farther outside the stock the tool comes down and the outermost cuts
  start, both for the Pocket and Adaptive Clearing; left out 0, below 0
  refused). A Pocket's or Adaptive Clearing's `inputs` may also be edges
  or sketch curves (Pocket Selection by a chain): a closed chain
  is an area as a face's outline is; an open chain is an open pocket,
  its stretches the walls and the straight way between its ends the open
  side, run out past the stock by `extension_method` and cleared from
  outside the stock in; it needs `stock_contours` (refused in words
  without it), and Rest Machining refuses one,
  `direction` (`climb`, `conventional`), `spindle`
  (`cw`, `ccw`), `coolant` (`off`, `flood`, `mist`, `air`), `entry`
  (`{"kind": "plunge"}`, `{"kind": "ramp", "angle"}`, `{"kind": "helix",
  "radius", "angle"}`), `tabs` `{count, width, height}` (contours), `lead`
  `{radius, linear, kind}` (`linear`: the Linear Lead-In Distance, none
  0; `kind` `arc` (default), `perpendicular` or `straight`, LK5a),
  `lead_out` (a Contour's or 2D Chamfer's lead out of its own, the same
  fields; none: Same as Lead-In), `entry_positions` (a Contour's or 2D
  Chamfer's Entry Positions: `point` inputs; Generate's operation `notes`
  says when one is not used), `tangential_extension` (a Contour's, mm; see [A Contour
  beside an open outline](commands.md#a-contour-beside-an-open-outline-mitcad3016)),
  `flipped_outlines` (a Contour's outlines cut on the other
  side of their line, by number:
  [A Contour's outlines each on its own side](commands.md#a-contours-outlines-each-on-its-own-side-mitcad3018)),
  a Contour's finishing (the Passes heading, mitcad#3020):
  `finishing_passes` `{count, stepover}` (Multiple Finishing Passes:
  `count` passes in all, 1 to 100, `stepover` (more than zero) apart from
  the outermost in, the last at the wall, each outline on its own side;
  a pass an inside outline has no room for is left out for that outline,
  the wall pass must fit; more than one pass is refused on the line and
  with holding tabs; with a ramp down the contour each pass ramps down,
  its laps going down at the ramp's feed or the cutting feed, the last
  pass's too, and only the last pass's level lap at the bottom, its
  repeat, overlap and leads at `finish_feedrate`, mitcad#3109),
  `finish_feedrate` (the last pass's feed, more than zero; the cutting
  feed when left out), `repeat_finishing_pass` (the last pass round a
  closed outline twice), `finishing_overlap` (how far the last pass runs
  on past its start round a closed outline, zero or more, short of the
  first tab; such a cut goes up to the retract height and back over its
  start between depths; open outlines ignore the repeat and the
  overlap); refused on other operations; left out or null, the toolpath
  is the one made without them, a Contour's depths:
  `finishing_stepdowns` `{count, stepdown}` (Finishing Stepdowns and
  Finishing Stepdown: the last `count` depths, 0 to 100, `stepdown`
  apart; the depths above them even at the step down; not deeper than the
  cut), `finish_only_at_final_depth` (the last finishing pass once, at the
  bottom; needs two or more finishing passes), `order_by_depth` (every
  pass at one depth before the next depth), `suppressed`. **Defaults:** the top is the stock's top;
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
