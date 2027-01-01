{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.remove_spline_point",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.remove_spline_point.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.remove_spline_point.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.remove_spline_point.json)

## Native command JSON Schema

Removes a point of a spline; the spline stays, fitted again through the rest or with one control point and one knot fewer. Constraints and dimensions on the point, and on a tangent handle a new end loses, go too (removed). sketch.remove of the point deletes the spline instead. Its reference: model\_reference \{"command": "sketch.remove\_spline\_point"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.remove_spline_point" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | The spline (c\<n\>) |  |
| ` point ` | ` string ` | Yes | Its fit or control point (p\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.remove_spline_point",
    "curve": "c3",
    "point": "p5",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes a point of a spline; the spline stays, fitted again through the rest or with one control point and one knot fewer. Constraints and dimensions on the point, and on a tangent handle a new end loses, go too (removed). sketch.remove of the point deletes the spline instead. Its reference: model_reference {\"command\": \"sketch.remove_spline_point\"}.",
  "examples": [
    {
      "cmd": "sketch.remove_spline_point",
      "curve": "c3",
      "point": "p5",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.remove_spline_point"
    },
    "curve": {
      "description": "The spline (c<n>)",
      "type": "string"
    },
    "point": {
      "description": "Its fit or control point (p<n>)",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "curve",
    "point"
  ],
  "title": "sketch.remove_spline_point",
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
| `sketch.remove_spline_point` | `curve` (a `spline` or a `fitted_spline`), `point` (one of its fit or control points) | the point leaves the spline, which stays and keeps its id: a fitted spline is fitted again through the rest, a spline by control points loses the point and one interior knot; constraints and dimensions on the point, and on a tangent handle the spline then no longer has, go with it (unlike `sketch.remove`, which deletes the spline with its point); one undo step `Remove Spline Point in <sketch>`, result `removed`; refused in words where too few points would remain, for a point another curve uses, a projected or derived offset's curve, and the point where a spline by control points closes; see [Remove Point on a spline](#remove-point-on-a-spline) |

### Sketch commands > Remove Point on a spline

`sketch.remove_spline_point` (`sketch/spline_points.rs`), the pair of
`sketch.insert_spline_point`: `sketch`, `curve` (a `spline` or a
`fitted_spline`), `point` (one of the points it lists). One undo step,
`Remove Spline Point in <sketch>`; the result's `removed` lists the
point and the constraints and dimensions that went with it. The spline
keeps its id. `sketch.remove` of the point is another edit: it deletes
every curve that uses the point, the spline too.

```json
{"cmd": "sketch.remove_spline_point", "sketch": "F1", "curve": "c3", "point": "p5"}
```

## Simplify Spline

- **How:** greedy removal by Remove Point's own operation
  ([`sketch.remove_spline_point`](#remove-point-on-a-spline)). Each step
  tries removing every point that may go (a fitted spline fitted again
  through the rest, a control point removed with one knot), takes the
  trial nearest the original (on a tie the first in the stored order) and
  makes it when it is within the tolerance; the spline is solved again
  after each removal, and the steps end when no trial fits.
