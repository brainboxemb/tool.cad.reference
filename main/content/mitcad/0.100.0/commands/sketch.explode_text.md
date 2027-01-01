{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.explode_text",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.explode_text.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.explode_text.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.explode_text.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.explode_text` | `text` (`t5`: a text or a QR code) | the text becomes plain, unconstrained, not construction lines and splines (degree 2 or 3, by their control points) where it is laid out at the command, the pieces of each contour sharing their end points; its frame or path curve stays; later features' names of its pieces rewritten to the new curves (a name that cannot be mapped is a warning); result: the editing commands' fields (`entities`, `removed`: the text), `made` (the new curves in order: contour by contour, piece by piece), `rewritten` (`{"uid", "name"}` of each feature changed), `warnings`; undo step `Explode Text in Sketch1`; refused in words for a text that does not exist or has no outlines; see [Explode Text](#explode-text) |

### Sketch commands > Sketch texts and QR codes

A sketch text (`sketch.add_text`, `sketch.edit_text`) and a QR code (a
text with `code`, `sketch.add_code`, `sketch.edit_code`) are kept in the
sketch's `texts` (see the sketch definition) and laid out at every solve;
their glyph contours bound profiles, but they are no sketch geometry:
Trim, Offset and the other sketch tools do not take them until
`sketch.explode_text` turns them into curves ([Explode
Text](#explode-text)). A text's place moves with `sketch.move`'s `texts`
([Moving and copying texts](#moving-and-copying-texts)).

#### Sketch commands > Sketch texts and QR codes > Explode Text

The outline pieces of a text or QR code are straight lines and quadratic
or cubic Bézier curves; each is exactly a sketch `line` or a `spline` of
degree 2 or 3 by its control points with the default clamped knots on
[0, 1], so the DXF export ([Texts in exported
files](#texts-in-exported-files)) and Explode Text lose nothing. The
mapping is one (`core/sketch/src/text_explode.rs`, `piece`).
`sketch.explode_text` replaces a text by plain sketch curves where it is
laid out at the command:

- One `line` per straight piece and one `spline` per Bézier piece (its
  control points as points). The pieces of a contour share their end
  points, so each contour stays a closed chain and the same profile
  regions come out (the same areas). The curves are unconstrained and
  not construction. A text's frame rectangle or path curve stays as it
  is. A contour whose pieces do not join (the sketch's "not closed"
  warning) is left out, with a warning.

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
  piece's, in the order the old loop ran. The source of a later sketch's
  projection follows the same way. The result's `rewritten` lists
  the features changed; the rewrite is part of the one undo step.

- A name that cannot be mapped stays as it was and is a warning, as for
  the other sketch edits that change the name of a region a later feature
  uses: `Fillet2 uses the edge E{…}, whose name changes: check it`;
  nothing is refused for it.

- Refused in words for a text that does not exist or has no outlines (a
  text of spaces).

### CAM: an operation's fields > Tool and inputs

- `inputs`:
  - `{"kind": "stock"}`;
  - `{"kind": "face", "body", "face"}`: a planar face level with the work
    plane, its loops at its height (a 3-axis operation's boundary takes a
    face of any shape: [CAM: 3-axis
    operations](#cam-3-axis-operations));
  - `{"kind": "region", "sketch", "region"}`: a sketch profile;
  - `{"kind": "edges", "body", "edges"}`;
  - `{"kind": "curves", "sketch", "curves": ["c3"]}`: the sketch's curves
    by id. A sketch text's id is refused with `A CAM operation cannot
    follow a sketch text: Explode Text turns it into sketch curves to pick
    instead.` (`sketch.explode_text` makes a text curves), any other name
    that is no curve's id with `An input of sketch curves names the
    sketch's curves by their ids, as the sketch query lists them.`
    (`text_outline_2588_tests`);
  - `{"kind": "point", "at"}`: a hole, a point reference or a cylindrical
    face's axis; for a [Helical Bore](#cam-helical-bore) a hole's wall, a
    circular edge or a sketch circle. A point on a part's sketch or
    construction point becomes `{"point": [x, y, z]}` where it was when the
    part's component is taken in ([Replace with a Link and Flatten](assemblies.md)),
    with `copies_of`, the bodies the part gave: on a nest's sheet the point
    goes with their copies. A typed text keeps it too. An edit that gives
    the same point without `copies_of` keeps it;
  - `{"kind": "body", "body", "occurrence"}`: the 3-axis operations'.
  - `{"kind": "avoid", "body", "face", "occurrence"}`: a face Slope
    Finishing keeps away from.
