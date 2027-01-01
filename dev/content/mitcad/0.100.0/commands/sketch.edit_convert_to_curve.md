{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.edit_convert_to_curve",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.edit_convert_to_curve.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.edit_convert_to_curve.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.edit_convert_to_curve.json)

## Native command JSON Schema

Edit Convert to Curve: changes the settings of a linked conversion (the record k\<n\> of sketch.convert\_to\_curve with linked) and fits its splines again from their pieces, keeping their ids; each setting left out stays as stored. Also brings an out-of-date record back to current when the new fit succeeds. Refused in words, the sketch unchanged, when the fit misses the tolerance with the control points allowed or a setting is out of range. One undo step. Result: fit, made (the splines), splines, tolerance, deviation (mm, the largest), control\_points (the most), settings (as stored). Its reference: model\_reference \{"command": "sketch.edit\_convert\_to\_curve"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.edit_convert_to_curve" ` | Yes |  |  |
| ` fit ` | ` string ` | Yes | The record (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` corner_angle ` | ` number \| null ` | No | Keep Sharp Corners' angle in degrees, 0 to 180; null: the default 30 |  |
| ` end ` | ` string ` | No | The end condition at the path's end | enum: ` ["position", "tangent"] ` |
| ` keep_corners ` | ` boolean ` | No | Keep joins that turn by more than corner\_angle sharp (open paths) |  |
| ` max_control_points ` | ` number \| string ` | No | The most control points a spline may have, a whole number from 4 to 60, or "auto" (the pieces' need plus three) |  |
| ` start ` | ` string ` | No | The end condition at the path's start | enum: ` ["position", "tangent"] ` |
| ` tolerance ` | ` number \| string ` | No | How far the splines may be from their pieces, mm, or "auto" (5 % of the median piece length) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.edit_convert_to_curve",
    "fit": "k8",
    "sketch": "F1",
    "tolerance": 0.5
  },
  {
    "cmd": "sketch.edit_convert_to_curve",
    "fit": "k8",
    "max_control_points": 20,
    "sketch": "F1",
    "tolerance": "auto"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edit Convert to Curve: changes the settings of a linked conversion (the record k<n> of sketch.convert_to_curve with linked) and fits its splines again from their pieces, keeping their ids; each setting left out stays as stored. Also brings an out-of-date record back to current when the new fit succeeds. Refused in words, the sketch unchanged, when the fit misses the tolerance with the control points allowed or a setting is out of range. One undo step. Result: fit, made (the splines), splines, tolerance, deviation (mm, the largest), control_points (the most), settings (as stored). Its reference: model_reference {\"command\": \"sketch.edit_convert_to_curve\"}.",
  "examples": [
    {
      "cmd": "sketch.edit_convert_to_curve",
      "fit": "k8",
      "sketch": "F1",
      "tolerance": 0.5
    },
    {
      "cmd": "sketch.edit_convert_to_curve",
      "fit": "k8",
      "max_control_points": 20,
      "sketch": "F1",
      "tolerance": "auto"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.edit_convert_to_curve"
    },
    "corner_angle": {
      "description": "Keep Sharp Corners' angle in degrees, 0 to 180; null: the default 30",
      "type": [
        "number",
        "null"
      ]
    },
    "end": {
      "description": "The end condition at the path's end",
      "enum": [
        "position",
        "tangent"
      ],
      "type": "string"
    },
    "fit": {
      "description": "The record (k<n>)",
      "type": "string"
    },
    "keep_corners": {
      "description": "Keep joins that turn by more than corner_angle sharp (open paths)",
      "type": "boolean"
    },
    "max_control_points": {
      "description": "The most control points a spline may have, a whole number from 4 to 60, or \"auto\" (the pieces' need plus three)",
      "type": [
        "number",
        "string"
      ]
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "start": {
      "description": "The end condition at the path's start",
      "enum": [
        "position",
        "tangent"
      ],
      "type": "string"
    },
    "tolerance": {
      "description": "How far the splines may be from their pieces, mm, or \"auto\" (5 % of the median piece length)",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "fit"
  ],
  "title": "sketch.edit_convert_to_curve",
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
| `sketch.edit_convert_to_curve` | `fit` (`k<n>`, a linked conversion's record), and any of `tolerance` (mm or `"auto"`), `max_control_points` (4–60 or `"auto"`), `keep_corners`, `corner_angle` (degrees 0–180, or null: 30), `start`, `end` (`"position"` or `"tangent"`) | Edit Convert to Curve: the record takes the settings given (the others as stored) and its splines are fitted again, keeping their ids; an out-of-date record becomes current; refused with nothing changed as [Linked and edited Convert to Curve](#linked-and-edited-convert-to-curve) says; result `fit`, `made`, `splines`, `tolerance`, `deviation`, `control_points`, `settings`; undo step `Edit Convert to Curve in <sketch>` |

### Sketch commands > Linked and edited Convert to Curve

**`sketch.edit_convert_to_curve`** (Edit Convert to Curve, one undo step
`Edit Convert to Curve in <sketch>`): the record `fit` takes the
settings given, the others as stored, and its splines are fitted again
with them, keeping their ids; an out-of-date record becomes current.

```json
{"cmd": "sketch.edit_convert_to_curve", "sketch": "F1", "fit": "k8", "tolerance": 0.5}
```

Refused with nothing changed: a record that does not exist, a value out
of range, end conditions or Keep Sharp Corners for a closed loop, a fit
that misses the tolerance (the refusal of Convert to Curve), and settings
that would group the pieces into other splines ("the corners of the
original pieces changed: they would make other splines"). The result:
`fit`, `made` (the splines), `splines` (each one's `spline`, `deviation`,
`control_points`), `tolerance` (Auto's value too), `deviation`,
`control_points` (the largest) and `settings` as stored.
