{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.import_points",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.import_points.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.import_points.json)

Import and export \> Point files into sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.import_points.json)

## Native command JSON Schema

Insert Points (mitcad#2232): x y coordinates, one point per line (two numbers separated by spaces, tabs, commas or semicolons; other lines skipped), into the sketch as one smooth spline or as points. Up to 30 points: a fit point spline through each; more: a cubic spline fitted by least squares within tolerance (at most 60 control points, a warning when that stops it). An airfoil (x in about 0 to 1, the Selig or Lednicer layout) is detected: one open spline from the trailing edge round the leading edge, chord along +X from the leading edge at at, a line across a blunt trailing edge, a point at the leading edge. One undo step. Result: curves, points, spline, closing\_line, leading\_edge, fit (through, least\_squares or null), control\_points, fit\_points, closed, airfoil, airfoil\_name, tolerance, deviation (mm), warnings. Its reference: model\_reference \{"command": "sketch.import\_points"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.import_points" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` airfoil ` | ` boolean ` | No | Read as an airfoil; default: when the points are one; false reads an airfoil as plain points |  |
| ` angle ` | ` number ` | No | An airfoil's angle of attack, radians; positive raises the leading edge |  |
| ` as ` | ` string ` | No | One spline (the default) or one sketch point per point | enum: ` ["spline", "points"] ` |
| ` at ` | ` array ` of (` number `) | No | Where the numbers' origin goes (an airfoil's leading edge, or its pivot): \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` chord ` | ` number ` | No | An airfoil's chord length, mm (default 100) |  |
| ` close_trailing_edge ` | ` boolean ` | No | A line between a blunt trailing edge's two ends | default: ` true ` |
| ` closed ` | ` boolean ` | No | The spline runs on from the last point to the first; default: when the first and last points coincide; never for an airfoil |  |
| ` flip ` | ` boolean ` | No | An airfoil mirrored across its chord | default: ` false ` |
| ` path ` | ` string ` | No | The .csv, .txt or .dat file to read (refused through MCP: give text) |  |
| ` pivot ` | ` number ` | No | The share of the chord at places and angle turns about: 0 the leading edge (default), 0.25 the quarter chord |  |
| ` scale ` | ` number ` | No | The numbers in the design's length unit times this (default 1; not for an airfoil) |  |
| ` text ` | ` string ` | No | The points' text instead of path, as a file would hold it |  |
| ` tolerance ` | ` number ` | No | The largest distance of a point from a fitted spline, mm; default the larger of 0.01 mm and half the last decimal place times the scale (chord) |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.import_points",
    "sketch": "F1",
    "text": "0 0\n10 5\n20 0\n30 5\n"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Insert Points (mitcad#2232): x y coordinates, one point per line (two numbers separated by spaces, tabs, commas or semicolons; other lines skipped), into the sketch as one smooth spline or as points. Up to 30 points: a fit point spline through each; more: a cubic spline fitted by least squares within tolerance (at most 60 control points, a warning when that stops it). An airfoil (x in about 0 to 1, the Selig or Lednicer layout) is detected: one open spline from the trailing edge round the leading edge, chord along +X from the leading edge at at, a line across a blunt trailing edge, a point at the leading edge. One undo step. Result: curves, points, spline, closing_line, leading_edge, fit (through, least_squares or null), control_points, fit_points, closed, airfoil, airfoil_name, tolerance, deviation (mm), warnings. Its reference: model_reference {\"command\": \"sketch.import_points\"}.",
  "examples": [
    {
      "cmd": "sketch.import_points",
      "sketch": "F1",
      "text": "0 0\n10 5\n20 0\n30 5\n"
    }
  ],
  "properties": {
    "airfoil": {
      "description": "Read as an airfoil; default: when the points are one; false reads an airfoil as plain points",
      "type": "boolean"
    },
    "angle": {
      "description": "An airfoil's angle of attack, radians; positive raises the leading edge",
      "type": "number"
    },
    "as": {
      "description": "One spline (the default) or one sketch point per point",
      "enum": [
        "spline",
        "points"
      ],
      "type": "string"
    },
    "at": {
      "description": "Where the numbers' origin goes (an airfoil's leading edge, or its pivot): [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "chord": {
      "description": "An airfoil's chord length, mm (default 100)",
      "type": "number"
    },
    "close_trailing_edge": {
      "default": true,
      "description": "A line between a blunt trailing edge's two ends",
      "type": "boolean"
    },
    "closed": {
      "description": "The spline runs on from the last point to the first; default: when the first and last points coincide; never for an airfoil",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.import_points"
    },
    "flip": {
      "default": false,
      "description": "An airfoil mirrored across its chord",
      "type": "boolean"
    },
    "path": {
      "description": "The .csv, .txt or .dat file to read (refused through MCP: give text)",
      "type": "string"
    },
    "pivot": {
      "description": "The share of the chord at places and angle turns about: 0 the leading edge (default), 0.25 the quarter chord",
      "type": "number"
    },
    "scale": {
      "description": "The numbers in the design's length unit times this (default 1; not for an airfoil)",
      "type": "number"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "text": {
      "description": "The points' text instead of path, as a file would hold it",
      "type": "string"
    },
    "tolerance": {
      "description": "The largest distance of a point from a fitted spline, mm; default the larger of 0.01 mm and half the last decimal place times the scale (chord)",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch.import_points",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP refuses path (a file read): give the points as text.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Import and export > Point files into sketches

| Command / query | Fields | Result |
|---|---|---|
| `sketch.import_points` | `sketch`; `path` (a `.csv`, `.txt` or `.dat` file) or `text` (its text: nothing is read); `as` (`spline`, the default, or `points`); `scale` (the file's numbers in the design's length unit, times this; default 1); `at` (where the file's origin goes, mm, default [0, 0]; an airfoil's leading edge); `closed` (default: when the first and last points coincide; refused for an airfoil); `tolerance` (mm; default the larger of 0.01 mm and half the file's last decimal place times `scale`, or times the chord for an airfoil); `airfoil` (default: when the file is one; false reads an airfoil file as plain points); for an airfoil `chord` (mm, default 100, in place of `scale`), `angle` (the angle of attack, radians, default 0: positive raises the leading edge), `pivot` (the share of the chord that `at` places and `angle` turns about: 0 the leading edge, the default; 0.25 the quarter chord), `flip` (mirrored across the chord, default false), `close_trailing_edge` (default true) | as other edits, and `curves` and `points` (how many were made), `spline`, `closing_line` and `leading_edge` (their ids or null), `fit` (`through`, `least_squares` or null for points), `control_points` (a fitted spline's), `fit_points` (a spline's through the points), `closed`, `airfoil`, `airfoil_name` (an airfoil file's name line, or null), `tolerance` and `deviation` (mm: the largest distance of a file point from the spline), `warnings`; one undo step named after the file, `Insert naca2412.dat` (`Insert Points` for a text) |

## Airfoils in a sketch

An airfoil is drawn from its values and kept as one object of the sketch.
Its definition, ranges and tolerance are the shared model's
([airfoils.md](../../../../docs/airfoils.md)); `sketch.import_points`, which
draws an airfoil file once, is separate.

### Airfoils in a sketch > An airfoil from a file

The reading, the fit and its tolerances are in
[airfoils.md](../../../../docs/airfoils.md#sections-from-a-file).
`sketch.import_points` draws a file once, as ordinary geometry.

### Import and export > Point files into sketches

`sketch.import_points` (`point_file.rs` and `point_fit.rs` of the sketch
crate) reads coordinates, one point per line:

- A line that starts with two numbers, separated by spaces, tabs, commas
  or semicolons and written with a decimal point (`-.00041`, `61.`,
  `1.5e-3`), is a point. Other lines are skipped: a header, an airfoil's
  name, `#` comments; the first of them ahead of any point is the file's
  name, later ones are counted in a warning. A third value on a line is
  ignored with a warning; a point repeated on the next line is read once.
  A file with fewer than two points is refused in words.

- An airfoil: a file whose x values lie in about 0 to 1 that runs from the
  trailing edge over the upper surface round the leading edge (its
  smallest x) back to the trailing edge (the Selig layout), or whose first
  line of numbers holds the two surfaces' point counts (`61. 61.`),
  followed by the upper and the lower surface each from the leading edge
  to the trailing edge (the Lednicer layout). The counts line is not a
  point; the surfaces are split by the counts (blank lines between them
  are not relied on) and put in the Selig order, the repeated leading-edge
  point dropped.

- The spline: up to 30 points become one spline through every point (a
  Fit Point Spline, `fitted_spline`, closed when `closed`). More are fitted
  by least squares with one cubic spline by control points (`spline` with
  its knots): chord-length parameters, the ends on the first and last
  point, knots added one at a time in the span the points are furthest
  from (between its middle two points), each fit's parameters corrected to
  the points' nearest places on the curve, as long as a point lies farther
  than `tolerance`; at most 60 control points, with a warning naming the
  deviation reached when that cap stops it. A closed list's fit starts and
  ends at its first point with the same tangent. Why not a spline through
  200 points: coordinates rounded to four to six digits put wiggles into
  the curvature of a cubic forced through all of them, which show on an
  extruded surface, and leave 200 points to drag; the fit is smooth, puts
  its knots where the curve turns fastest (an airfoil's leading edge),
  and keeps a few dozen control points to edit.

- An airfoil is always one open spline in the Selig order, its chord along
  the sketch's +X from the leading edge, `chord` long (the file's x extent
  scaled to it), turned clockwise by `angle` about the pivot. A sharp
  trailing edge (both ends within 1e-6 mm) keeps its corner: the spline's
  two ends are one point. A blunt one gets a line between its two ends
  (with `close_trailing_edge`), so the profile is closed and extrudes at
  once. A sketch point marks the leading edge.

- `as: points`: one sketch point per point of the file (an airfoil's in
  the Selig order), nothing else.

- Through MCP the command takes `text` only; `path` is a file read.
