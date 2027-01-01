{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_print_bed_face",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_print_bed_face.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_print_bed_face.json)

Print bed faces

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_print_bed_face.json)

## Native command JSON Schema

Sets the planar face of a body that lies on the print bed, or takes it away. Its reference: model\_reference \{"command": "set\_print\_bed\_face"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_print_bed_face" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` face ` | ` string \| null ` | No | A planar face of the body at the marker by its topological name; null or left out takes it away |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_print_bed_face",
    "face": "F1:top",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the planar face of a body that lies on the print bed, or takes it away. Its reference: model_reference {\"command\": \"set_print_bed_face\"}.",
  "examples": [
    {
      "cmd": "set_print_bed_face",
      "face": "F1:top",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_print_bed_face"
    },
    "face": {
      "description": "A planar face of the body at the marker by its topological name; null or left out takes it away",
      "type": [
        "string",
        "null"
      ]
    },
    "uid": {
      "description": "The body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_print_bed_face",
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

Print bed faces

| Command | Fields | Result |
|---|---|---|
| `set_print_bed_face` | `uid` (body), `face` (a topological name of a planar face of the body at the marker; null or left out takes the body's print orientation away, a face or a direction) | undo step `Set Print Bed Face of Body1` / `Clear Print Bed Face of Body1` unless nothing changes; it recomputes nothing but print-shaped and print-bridged holes ([hole](holes-machine-elements.md#hole) `print_shape` and `print_bridging`, whose roofs point away from the bed and whose recesses that open toward it are bridged) and [splits for the print bed](#split-for-the-print-bed-split_for_bed), which lay their bodies by it. A body that is not there or is no solid or mesh body (a surface body is not printed), a name that is no face name or names no face of the body, and a face that is not planar are refused |

### Feature definitions > hole

- `print_shape` (optional): how a hole printed lying is shaped, for FDM
  printing: `round` (the default), `teardrop` or `flat_roof`. A round hole
  whose axis lies parallel to the print bed prints with an unsupported
  roof that sags, out-of-round and undersized. Over the hole's
  cylindrical part (and a counterbore's or counterdrill's wider one) its
  upper arc then gives way to two sides at 45° to the bed's normal,
  tangent to the circle: a `teardrop` meets them at a point the radius ×
  √2 above the axis; a `flat_roof` cuts them short with a flat roof that
  bridges, `roof_sag` above the circle so that the bridge sags onto it (a
  roof above the point leaves the point). The lower arc keeps the
  diameter.
  - The bed is the participant bodies' [print bed
    faces](printing.md#print-bed-faces) (`set_print_bed_face`): the first participant
    that has one, as it is found before the hole, its outward normal
    down; the design's −Z is down when none has one (as the 3D print
    export and Print Analysis take it). Each hole whose axis lies
    parallel to the bed gets its roof pointing away from it; a hole whose
    axis does not stays round (all of them round: an information on the
    feature). A bed face the participants have that is not found before
    the hole leaves the holes round, with a warning. Setting or clearing
    a print bed face evaluates print-shaped holes again.
  - `roof_sag` (`flat_roof` only, greater than zero, 0.4 mm when left
    out): usually the [printed fit parameter](printing.md#printed-fit-parameters)
    `hole_roof_sag` (0.4 mm, created when a field names it).
  - Only the solid is shaped: the hole keeps its `diameter`, its callout
    and the drawing's size (`hole_callouts`). Not with a `press_fit`, a
    `taper`, or a modelled or tapering thread (a cosmetic thread is fine:
    its bore takes the roof).
  - Faces besides the round hole's: `hole<i>.roof0` and `hole<i>.roof1`
    (the sides, counterclockwise about the hole's direction after the
    wall), `hole<i>.roof` (the flat roof), `hole<i>.roof_end` (the roof's
    end where the cylindrical part ends; on a flat bottom the bottom, also
    `hole<i>.tip`), and a counterbore's `hole<i>.cbore_roof0`,
    `cbore_roof1`, `cbore_roof` and `cbore_roof_end`.
  - Tests: `print_shape_hole_tests` (core/model-tests/features-holes),
    `test_print_shapes` (geometry/tests/test_hole.cpp).

## Print bed faces

```json
{"cmd": "set_print_bed_face", "uid": "F2.b0", "face": "F2:end(r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]})"}
{"cmd": "export", "path": "print.3mf", "bodies": ["F2.b0"], "on_bed": true, "dialect": "bambu_studio"}
```

Print Analysis starts from the bed face as the export does
([Print analysis](#print-analysis)).

## A body's print orientation

| Command | Fields | Result |
|---|---|---|
| `set_print_orientation` | `uid` (body), `face` (a planar face of the body at the marker by its topological name) or `down` ([x, y, z], any length; not both); neither takes the orientation away | `print_orientation` as the `bodies` query gives it (null when taken away); undo step `Set Print Orientation of Body1` / `Clear Print Orientation of Body1` unless nothing changes; it recomputes what `set_print_bed_face` recomputes: print-shaped and print-bridged holes and splits for the print bed |

- **Refused**: a body that is not there or is no solid or mesh body (`Body2
  is no solid or mesh body: it is not printed`), a direction without a
  length (`the direction down onto the print bed must have a length`),
  both fields (`give the print orientation either as a face or as a
  direction down`), and a face as `set_print_bed_face` refuses it.

- **One orientation**: a face replaces a direction and a direction a
  face; `set_print_bed_face` sets the face the same way, and its null
  takes either away. The direction is kept as a unit vector.
