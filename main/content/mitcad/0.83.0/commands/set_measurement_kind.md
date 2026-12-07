{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "set_measurement_kind",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/set_measurement_kind.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/set_measurement_kind.json)

Measurement objects

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/set_measurement_kind.json)

## Native command JSON Schema

Changes what a measurement shows of its picks. Its reference: model\_reference \{"command": "set\_measurement\_kind"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_measurement_kind" ` | Yes |  |  |
| ` kind ` | ` string ` | Yes | What it shows; a dimension stays a dimension, a note a note | enum: ` ["distance", "angle", "offset", "axis_distance", "center_distance", "radius", "diameter", "note", "datum", "frame", "hole_callout", "material", "process_note"] ` |
| ` name ` | ` string ` | Yes | The annotation (measurement) by its name (Distance1) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_measurement_kind",
    "kind": "offset",
    "name": "Distance1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes what a measurement shows of its picks. Its reference: model_reference {\"command\": \"set_measurement_kind\"}.",
  "examples": [
    {
      "cmd": "set_measurement_kind",
      "kind": "offset",
      "name": "Distance1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_measurement_kind"
    },
    "kind": {
      "description": "What it shows; a dimension stays a dimension, a note a note",
      "enum": [
        "distance",
        "angle",
        "offset",
        "axis_distance",
        "center_distance",
        "radius",
        "diameter",
        "note",
        "datum",
        "frame",
        "hole_callout",
        "material",
        "process_note"
      ],
      "type": "string"
    },
    "name": {
      "description": "The annotation (measurement) by its name (Distance1)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "kind"
  ],
  "title": "set_measurement_kind",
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

Measurement objects

| Command | Fields | Result |
|---|---|---|
| `set_measurement_kind` | `name`, `kind` | undo step `Kind of Distance1` unless nothing changes |

## Measurement objects

The kinds (`kind`) and the picks they take:

- **Kept.** `add_measurement` measures the picks first and refuses those
  that are not there (`the measurement's picks: …`) and a kind they do not
  have (`the picks have no offset; they have distance, angle`). Without a
  `kind` it takes the first the picks have of: a circle's `diameter` (an
  arc's `radius`); of two picks `offset`, then `axis_distance`, then
  `center_distance`, then `distance` (each when longer than 1e-6 mm), then
  `angle` (two picks that touch), else `distance`. One pick without a
  circle has nothing to keep. Names are the measurements' own (an
  analysis or a body may have the same). `set_measurement_kind` refuses a
  kind the picks do not have now.

## Annotations

Dimensions and leader notes kept in the design (mitcad#702,
`core/model/src/document/annotations.rs`, `api/annotations.rs`,
`iso286.rs`), grown from the [measurement objects](#measurement-objects):
every measurement object is an annotation and the measurement commands are
short forms of these. ISO 129 style and millimetres. An annotation is a
dimension (`kind` one of the measurement kinds) or a leader note (`kind`
`note`); it has the measurement's `name`, `color`, `visible` and picks, and:

- **Checked.** A note points at one pick, which gives it a point (a body
  picked without `at` gives none), and needs a text; it has no format or
  tolerance, a dimension no `text`; a note stays a note and a dimension a
  dimension. A fit code is a length's (`a fit code is a length's
  tolerance`); codes not covered are refused with the reason. Several are
  edited without a new name or picks. Other picks or another kind draw
  the dimension afresh (its places back to the defaults; between an angle
  and a length its tolerance dropped too, here and in
  `set_measurement_kind`); picks whose kind is gone take their first (as
  `add_measurement`'s default). Another first pick drops a `plane` direction
  and a note's `at` (kept in the old pick's coordinates) unless given anew;
  a note edited so must still give a point, as when added.
