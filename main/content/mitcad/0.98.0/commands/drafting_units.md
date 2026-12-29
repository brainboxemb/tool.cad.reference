{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drafting_units",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/drafting_units.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/drafting_units.json)

2D drafting \> \`drafting\_units\`

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/drafting_units.json)

## Native command JSON Schema

Sets a drawing's 2D drafting unit and formats (mitcad#4900) in one undo step: the unit its model space's lengths are in, which the drafting commands and queries take and give (a sheet's paper space stays in millimeters), and how lengths and angles are typed and shown. The values stay as they are. Fields left out keep theirs. Result: drawing, units. Its reference: model\_reference \{"command": "drafting\_units"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_units" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` angle_base ` | ` number ` | No | The direction of angle 0, radians |  |
| ` angle_clockwise ` | ` boolean ` | No | Angles grow clockwise |  |
| ` angle_format ` | ` string ` | No |  | enum: ` ["degrees", "degrees_minutes_seconds", "gradians", "radians", "surveyor"] ` |
| ` angle_precision ` | ` integer ` | No |  | minimum: ` 0 `; maximum: ` 8 ` |
| ` length_format ` | ` string ` | No |  | enum: ` ["scientific", "decimal", "engineering", "architectural", "fractional"] ` |
| ` length_precision ` | ` integer ` | No | Decimal places, or the fraction's denominator as a power of 2 | minimum: ` 0 `; maximum: ` 8 ` |
| ` unit ` | ` string ` | No | The unit | enum: ` ["unitless", "inches", "feet", "miles", "millimeters", "centimeters", "meters", "kilometers", "microinches", "mils", "yards", "angstroms", "nanometers", "microns", "decimeters", "decameters", "hectometers", "gigameters", "astronomical_units", "light_years", "parsecs", "us_survey_feet", "us_survey_inches", "us_survey_yards", "us_survey_miles"] ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_units",
    "drawing": "D1",
    "length_format": "architectural",
    "length_precision": 4,
    "unit": "inches"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a drawing's 2D drafting unit and formats (mitcad#4900) in one undo step: the unit its model space's lengths are in, which the drafting commands and queries take and give (a sheet's paper space stays in millimeters), and how lengths and angles are typed and shown. The values stay as they are. Fields left out keep theirs. Result: drawing, units. Its reference: model_reference {\"command\": \"drafting_units\"}.",
  "examples": [
    {
      "cmd": "drafting_units",
      "drawing": "D1",
      "length_format": "architectural",
      "length_precision": 4,
      "unit": "inches"
    }
  ],
  "properties": {
    "angle_base": {
      "description": "The direction of angle 0, radians",
      "type": "number"
    },
    "angle_clockwise": {
      "description": "Angles grow clockwise",
      "type": "boolean"
    },
    "angle_format": {
      "enum": [
        "degrees",
        "degrees_minutes_seconds",
        "gradians",
        "radians",
        "surveyor"
      ],
      "type": "string"
    },
    "angle_precision": {
      "maximum": 8,
      "minimum": 0,
      "type": "integer"
    },
    "cmd": {
      "const": "drafting_units"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "length_format": {
      "enum": [
        "scientific",
        "decimal",
        "engineering",
        "architectural",
        "fractional"
      ],
      "type": "string"
    },
    "length_precision": {
      "description": "Decimal places, or the fraction's denominator as a power of 2",
      "maximum": 8,
      "minimum": 0,
      "type": "integer"
    },
    "unit": {
      "description": "The unit",
      "enum": [
        "unitless",
        "inches",
        "feet",
        "miles",
        "millimeters",
        "centimeters",
        "meters",
        "kilometers",
        "microinches",
        "mils",
        "yards",
        "angstroms",
        "nanometers",
        "microns",
        "decimeters",
        "decameters",
        "hectometers",
        "gigameters",
        "astronomical_units",
        "light_years",
        "parsecs",
        "us_survey_feet",
        "us_survey_inches",
        "us_survey_yards",
        "us_survey_miles"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_units",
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

### `drafting_units`

```json
{"cmd": "drafting_units", "drawing": "D1", "unit": "inches",
 "length_format": "architectural", "length_precision": 4}
```

- Sets the fields given of the drawing's unit and formats (above); the
  values stay as they are. A new unit sets the measurement too (metric
  for a metric unit or none), whose line type set new line types come
  from. One undo step, `Change the drafting units of Drawing1`; refused
  for a unit or format that is none and a precision over 8.
- Answer: `drawing`, `units`.

**The header** (`mitcad_drafting::header::Header`) is saved with the
drawing (the saved form's `header`, version 3: versions 1 and 2 load as
millimeter drawings, their `CHAIN` line type named `CENTER`) and read
from a DXF file's `HEADER` section: the unit and formats above,
`measurement` (`$MEASUREMENT`: `metric` or `imperial`; a file without
one follows its unit), `ltscale`, `psltscale`, `msltscale`, `celtscale`
(`$LTSCALE`, `$PSLTSCALE`, `$MSLTSCALE`, `$CELTSCALE`), `cannoscale`
(`$CANNOSCALE`, `"1:1"`), `pdmode`, `pdsize`, `lwdisplay`; every other
variable kept in `others` as the file has it (`{"name": "$ACADVER",
"groups": [[1, "AC1027"]]}`), `$HANDSEED` in the seed. Fields at their
defaults are left out. `Header::to_dxf` gives the variables back for the
writer; `Header::dash_scale` (line type scales, a
viewport's scale with `psltscale`, the annotation scale with
`msltscale`) and `Header::point_size` (`pdsize`) are the renderer's and
the plot's. A new entity drawn by a command
takes `celtscale` as its `linetype_scale`.

**Line types follow the measurement:** a metric (or unitless) drawing's
come from the ISO set (millimeters: `CENTER`, `HIDDEN`, `DASHED`,
`PHANTOM` and ISO 128's `ACAD_ISO02W100` to `ACAD_ISO15W100`), an
imperial one's from the imperial set (inches: `CENTER`, `HIDDEN`,
`DASHED`, `PHANTOM`, `DOT`, `DASHDOT`, `DIVIDE`, `BORDER`). A new
drawing has `Continuous`, `DASHED`, `CENTER` and `PHANTOM` of its set;
`Tables::load_linetype` adds another of the set by name. A DXF file's
own line types are kept as they are.

**Line weights** are the 24 standard ones and the three special values
only; a DXF file's other weight is read as the nearest standard one.

Code: `core/drafting/src/units.rs`, `header.rs`, `tables.rs`
(`ISO_LINETYPES`, `IMPERIAL_LINETYPES`), `entity.rs`
(`STANDARD_LINEWEIGHTS`), `dxf/read.rs`, `save.rs`,
`core/model-api/src/drafting.rs` (`drafting_units`). Tests:
`core/drafting/src/units/tests.rs`, `header/tests.rs`,
`dxf/tests.rs` (`lengths_keep_the_file_unit`: an inch, a meter and a
unitless file read, saved and read again unchanged),
`save_tests.rs`, `entity_tests.rs`,
`core/model-tests/api/src/drafting_units_4900_tests.rs` and
`core/model/src/drawing/drafting_def.rs` (an inch viewport).


### 2D drafting > Measure, inquiry and the clipboard

The drafting command line's measures and List report without changing
the drawing (no undo step); its CopyClip, CopyBase and PasteClip copy
entities with what they need of their drawing to a clip that any drawing
of any design pastes. Every value is shown in the drawing's units and
formats (`drafting_units`: decimal, engineering, architectural,
fractional or scientific lengths; degrees, gradians, radians, surveyor's
units or degrees, minutes and seconds), a sheet's paper space in its
millimeters.

### 2D drafting > 2D drafting: the command line's history, Undo and Redo typed, Line Type, Match Properties, Units and variables

**Units** (`units`, `UN`; transparent): *Length format* (*Scientific*,
*Decimal*, *Engineering*, *Architectural*, *Fractional*), *Length
precision (decimal places)* (0 to 8), *Angle format* (*Decimal Degrees*,
*Deg/Min/Sec*, *Grads*, *Radians*, *Surveyor's Units*), *Angle precision
(decimal places)*, *Direction of angle 0* (an angle counter-clockwise
from the x axis), *Angles measured* (*Counterclockwise*, *Clockwise*) and
*Insertion unit* (a unit's name as `drafting_units` takes it; the
drawing's measurement follows it), each with the drawing's own as its
default and applied at once, as `drafting_units` sets them.
