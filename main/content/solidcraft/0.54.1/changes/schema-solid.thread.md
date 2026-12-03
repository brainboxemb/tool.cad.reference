{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "solid.thread — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-solid.thread.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/solid.thread.md)

[Current command](../commands/solid.thread.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/Plane/anyOf ` | See value pair 2 | See value pair 2 |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/chamfer_angle/description ` | `` "A chamfered tip's angle to the axis. Default: 45 deg. Only with `tip: start` or `both`." `` | `` "A chamfered end's angle to the axis, on any thread, cosmetic or modelled: a shaft's tip, a\nhole's countersunk entry. Default: 45 deg. Only with `tip: start` or `both`." `` |
| ` /properties/chamfer_depth/description ` | See value pair 5 | See value pair 5 |
| ` /properties/class ` | See value pair 6 | See value pair 6 |
| ` /properties/designation/description ` | See value pair 7 | See value pair 7 |
| ` /properties/form/description ` | See value pair 8 | See value pair 8 |
| ` /properties/form/type ` | ` ["string", "null"] ` | **Not present** |
| ` /properties/modeled/description ` | See value pair 10 | See value pair 10 |
| ` /properties/series ` | See value pair 11 | See value pair 11 |
| ` /properties/steep_flank/description ` | See value pair 12 | See value pair 12 |
| ` /properties/tip/description ` | See value pair 13 | See value pair 13 |

#### Value pair 1: ` /$defs/Direction3 `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 2: ` /$defs/Plane/anyOf `

**0.53.0**

```json
[
  {
    "type": "string"
  },
  {
    "maximum": 18446744073709551615,
    "minimum": 0,
    "type": "integer"
  },
  {
    "anyOf": [
      {
        "properties": {
          "x_dir": {
            "$ref": "#/$defs/Point3"
          },
          "y_dir": {
            "$ref": "#/$defs/Point3"
          }
        },
        "required": [
          "x_dir",
          "y_dir"
        ]
      },
      {
        "properties": {
          "normal": {
            "$ref": "#/$defs/Point3"
          }
        },
        "required": [
          "normal"
        ]
      }
    ],
    "properties": {
      "origin": {
        "$ref": "#/$defs/PointExpr3"
      }
    },
    "type": "object"
  }
]
```

**0.54.1**

```json
[
  {
    "type": "string"
  },
  {
    "maximum": 18446744073709551615,
    "minimum": 0,
    "type": "integer"
  },
  {
    "anyOf": [
      {
        "properties": {
          "x_dir": {
            "$ref": "#/$defs/Direction3"
          },
          "y_dir": {
            "$ref": "#/$defs/Direction3"
          }
        },
        "required": [
          "x_dir",
          "y_dir"
        ]
      },
      {
        "properties": {
          "normal": {
            "$ref": "#/$defs/Direction3"
          }
        },
        "required": [
          "normal"
        ]
      }
    ],
    "properties": {
      "origin": {
        "$ref": "#/$defs/PointExpr3"
      }
    },
    "type": "object"
  }
]
```

#### Value pair 3: ` /description `

**0.53.0**

```json
"Put a cosmetic or modelled thread on cylindrical faces: a shaft's (external) or a hole's\n(internal). Cosmetic: the model is unchanged and `model.threads` lists the thread. Modelled\n(`modeled: true`): the thread's profile is cut into the body. Past a free end the groove runs\nout a pitch into the air (or through a chamfer). At a shoulder, a head or a blind hole's bottom\nit stops with its section clear of it. A hole as wide as the thread or wider is narrowed to the\nthread's minor diameter first, and the reply's `warning` says so, unless its wall is open along\nthe thread (a cross hole, a cut through the side, a slanted end), which is refused with the\ndrill to use. A shaft thicker than the thread is refused with the size to make it. One undo\nstep."
```

**0.54.1**

```json
"Put a cosmetic or modelled thread on cylindrical faces: a shaft's (external) or a hole's\n(internal). Cosmetic: the model is unchanged and `model.threads` lists the thread. Modelled\n(`modeled: true`): the face is set to the thread's own size first (a shaft's to its major\ndiameter, a hole's to its minor: the middle of the class's limits with a class, else the basic\nsize; a taper thread's shaft thinner than its pipe is set to the pipe and its hole wider than\nits tap drill to the drill, so its crests follow its taper), so a 6.2 mm shaft threaded M6 is\nan M6 shaft, and the thread's profile is cut into the body there. A face that can't be set to\nthe size is refused, saying why. Past a free end the groove runs out a pitch into the air (or through a\nchamfer). At a shoulder, a head or a blind hole's bottom it stops with its section clear of it.\nOne undo step."
```

#### Value pair 5: ` /properties/chamfer_depth/description `

**0.53.0**

```json
"A chamfered tip's depth, radial from the major diameter. Default for a metric thread: down to\nthe external minor diameter d3 = d - 1.226869 P (ISO 724), the largest ISO 4753 allows; other\nforms give their own. Only with `tip: start` or `both`."
```

**0.54.1**

```json
"A chamfered end's depth, radial: on a shaft from the major diameter, in a hole from the\nminor. Default for a metric shaft: down to the external minor diameter d3 = d - 1.226869 P\n(ISO 724), the largest ISO 4753 allows; for every other thread as far past its root in\nproportion to its depth (1.226869 / 1.082532 of it). Only with `tip: start` or `both`."
```

#### Value pair 6: ` /properties/class `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "The thread's tolerance class: one the thread service gives the thread on the face's side (a\nshaft's `6g` or `2A`, a hole's `6H` or `2B`). A modelled thread is made at the middle of its\ntolerances; a cosmetic one carries it for drawings.\nA class the designation writes after the size (`1/4-20 UNC-2A`) is its class too; given\nboth, they must agree. Blank text is the same as left out. Needs `designation`.",
  "type": [
    "string",
    "null"
  ]
}
```

#### Value pair 7: ` /properties/designation/description `

**0.53.0**

```json
"The size, as its standard writes it: metric \"M8\", \"M8x1\", \"M16xPh3P1.5\", with an optional\nISO 965-1 tolerance class kept in the callout (\"M8-6g\" on a shaft, \"M8-6H\" in a hole); unified\n\"1/4-20 UNC-2A\", \"#10-32 UNF\"; trapezoidal \"Tr20x4\", \"Tr40x14(P7)\"; buttress \"S20x4\"; acme\n\"1/2-10 ACME\"; buttress_asme \"2.5-8 BUTT\"; bspp \"G 1/2\"; rp \"Rp 1/2\"; bspt \"R 1/2\"\n(external) or \"Rc 1/2\" (internal); npt \"1/2-14 NPT\". Blank text is the same as left out.\nAlso accepts a text parameter name or a text expression, as in sketch.text\n(`size_name` or `'M' + number(size, 0)`). Literal designations take precedence.\nThe expression is saved and evaluated on every rebuild, including configuration changes.\nAn unknown evaluated designation is refused with its evaluated text.\npitch x included angle, mm and degrees, 20° to 90°). Blank text is the same as left out.\nDefault: the standard size that fits the face: a shaft by its major diameter, a hole by its\nnominal diameter (a 12 mm hole is M12), else the size whose tap drill it is."
```

**0.54.1**

```json
"The size, as the thread service reads it, of any series, kept as given: metric \"M8\", \"M8x1\",\na custom \"M7x0.9\", \"M16xPh3P1.5\" (lead 3, pitch 1.5), \"M8x1-LH\" (left-handed); Unified\n\"1/4-20 UNC\", \"1/4-20 UNC-2A\" (with its class), \"#10-32 UNF\"; Whitworth\n\"1/4 BSW\" (or \"1/4-20 BSW\"), \"7/32 BSF\", \"2BA\"; pipe \"G 1/2\", \"R 1/2\" (external taper),\n\"Rc 1/2\" (internal taper), \"Rp 1/2\" (internal parallel), \"1/2-14 NPT\", \"Pg 9\"; power\n\"Tr20x4\", \"Tr40x14(P7)\", \"1/2-10 ACME\", \"1/2-10 Stub ACME\", \"S20x4\", \"2.5-8 BUTT\"; the\nknuckle thread \"Rd 40 x 1/6\", cosmetic only (its round form is no polygon to cut); a custom\nthread off the standards' lists (series `custom`): `Custom <d>x<P>x<angle>` in mm and\ndegrees for a V (ISO 68-1's V at 20 to 90°), or `Custom <symbol><d>x<P>` in mm for `Tr`\n(30°), `Acme` (29°), `S` (3°/30° buttress), `Butt` (7°/45° buttress) or `Square`, in any\ncase: \"Custom 10x1.5x60\", \"Custom Tr20x2.5\". Blank text is the same as left out.\nAlso accepts a text parameter name or a text expression, as in sketch.text\n(`size_name` or `'M' + number(size, 0)`). A designation the thread service reads takes\nprecedence. The expression is saved and evaluated on every rebuild, including configuration\nchanges; an unknown evaluated designation is refused with its evaluated text. Default: the size of the series\nthat fits the face, from its catalogue sizes: a shaft the size whose major diameter is\nnearest, a hole the size whose major diameter it is (a 12 mm hole is M12), else the size\nwhose drill is nearest; past the series' largest size, the sizes its family lists beyond it\nat their coarsest pitch, ISO 261's for ISO metric (a 100 mm shaft is M100x6); a face past\nevery size is refused (a custom thread has none: it needs its designation)."
```

#### Value pair 8: ` /properties/form/description `

**0.53.0**

```json
"The thread's form: metric (ISO 68-1), unified (ASME B1.1), trapezoidal (ISO 2904), acme (ASME B1.5), buttress (DIN 513, 3°/30°), buttress_asme (ASME B1.9, 7°/45°), bspp (ISO 228-1, 55° parallel), rp (ISO 7-1's parallel internal thread), bspt (ISO 7-1, 55° taper), npt (ASME B1.20.1, 60° taper) or custom (not a standard: the ISO 68-1 basic profile at the included angle its designation gives, 20° to 90°). Matching ignores case and surrounding spaces. square is refused: no current standard defines it. Default: the form `designation` names, else metric."
```

**0.54.1**

```json
"Gone: always refused, with a note. Give `series` instead: a series key such as\n`iso_metric_coarse` or `unc`, or the catalogue's name for one."
```

#### Value pair 10: ` /properties/modeled/description `

**0.53.0**

```json
"True: cut the thread into the body. False: a cosmetic thread, which leaves the model as it\nis. Default: false."
```

**0.54.1**

```json
"True: set the face to the thread's own size and cut the thread into the body there, the\nthread service's groove of its series, at the middle of the class with one (a knuckle thread\nis refused: its round form is no polygon). False: a cosmetic thread, which leaves the model\nas it is. Default: false."
```

#### Value pair 11: ` /properties/series `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "The thread's series, by its key (iso_metric_coarse, iso_metric_fine, mj, unc, unf, unef, un_constant_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp_g, bspt_r, pg, acme, stub_acme, trapezoidal, square, buttress_metric, buttress_inch, whitworth_bsw, whitworth_bsf, ba, knuckle, sti_inch, sti_metric, custom) or the catalogue's name for it (`UNC`, `Whitworth BSW`, `ISO metric coarse (M)`, `Custom`); matching ignores case and surrounding spaces. Without a designation the face is sized from the series' catalogue sizes; with one, the designation must name a thread of the series. custom is a thread off the standards' lists, made from its designation alone (`Custom 10x1.5x60`, `Custom Tr20x2.5`): it lists no sizes, so it needs one. Blank text is the same as left out. Default: the series `designation` names, else iso_metric_coarse.",
  "type": [
    "string",
    "null"
  ]
}
```

#### Value pair 12: ` /properties/steep_flank/description `

**0.53.0**

```json
"For the buttress forms only (refused with any other form): which end of the thread the steep flank of the screw's teeth faces, start or end. Default: end, the way the thread's axis points."
```

**0.54.1**

```json
"For buttress threads only, the series buttress_metric and buttress_inch and a custom thread of the S or Butt profile (refused with any other thread): which end of the thread the steep flank of the screw's teeth faces, start or end. Default: end, the way the thread's axis points."
```

#### Value pair 13: ` /properties/tip/description `

**0.53.0**

```json
"Modelled external threads: a chamfered end as in ISO 4753, the last teeth tapering into the cone. none; start (the end the thread starts from, which must be free); or both (each free end the thread reaches). Default: none. A cosmetic thread refuses start and both."
```

**0.54.1**

```json
"Chamfered ends, on any thread, cosmetic or modelled: on a shaft a chamfered end as in ISO 4753, the last teeth tapering into the cone; in a hole a countersunk entry. none; start (the end the thread starts from, which must be free: not with an `offset`, which starts the thread inside the face); or both (each free end the thread reaches). Default: none."
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/ModelThread/properties/class ` | **Not present** | `` {"description": "Its tolerance class as written (a Thread's `class`, a tapped hole's `thread_class`), such as\n`6g` or `2B`. Left out when none was given.", "type": ["string", "null"]} `` |
| ` /$defs/ModelThread/properties/form ` | ` {"$ref": "#/$defs/ThreadForm", "description": "Its form."} ` | **Not present** |
| ` /$defs/ModelThread/properties/series ` | **Not present** | ` {"$ref": "#/$defs/ThreadSeries", "description": "Its series in the thread catalogue, by its key."} ` |
| ` /$defs/ModelThread/required ` | ` ["feature", "body", "designation", "major_diameter", "radius", "pitch", "internal", "form", "hand", "starts", "axis_point", "axis", "start", "end"] ` | ` ["feature", "body", "designation", "major_diameter", "radius", "pitch", "internal", "series", "hand", "starts", "axis_point", "axis", "start", "end"] ` |
| ` /$defs/ThreadForm ` | See value pair 5 | See value pair 5 |
| ` /$defs/ThreadSeries ` | See value pair 6 | See value pair 6 |
| ` /properties/warning/description ` | ` "A warning from the evaluation, such as a hole narrowed to the thread's minor diameter.\nLeft out when there is none." ` | ` "A warning from the evaluation, such as a groove that could not be run down to a shoulder.\nLeft out when there is none." ` |

#### Value pair 5: ` /$defs/ThreadForm `

**0.53.0**

```json
{
  "description": "A thread form: ISO metric and Unified inch 60°, metric trapezoidal 30°, Acme 29°, metric buttress 3°/30°,\nbuttress inch 7°/45°, square, the 55° and 60° pipe threads, and a custom profile (the ISO 68-1\nbasic profile at the included angle its designation gives).",
  "enum": [
    "metric",
    "unified",
    "trapezoidal",
    "acme",
    "buttress",
    "buttress_asme",
    "square",
    "bspp",
    "rp",
    "bspt",
    "npt",
    "custom"
  ],
  "type": "string"
}
```

**0.54.1**

Not present.

#### Value pair 6: ` /$defs/ThreadSeries `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "A series of the thread catalogue, by its key: the items of the thread service's catalogue, in its order, each under the catalogue's name for it; the last, custom, a thread off the standards' lists, made from its designation (`Custom 10x1.5x60` for a 60 degree V, `Custom Tr20x2.5`).",
  "oneOf": [
    {
      "const": "iso_metric_coarse",
      "description": "ISO metric coarse (M).",
      "type": "string"
    },
    {
      "const": "iso_metric_fine",
      "description": "ISO metric fine (M).",
      "type": "string"
    },
    {
      "const": "mj",
      "description": "MJ.",
      "type": "string"
    },
    {
      "const": "unc",
      "description": "UNC.",
      "type": "string"
    },
    {
      "const": "unf",
      "description": "UNF.",
      "type": "string"
    },
    {
      "const": "unef",
      "description": "UNEF.",
      "type": "string"
    },
    {
      "const": "un_constant_pitch",
      "description": "UN constant pitch.",
      "type": "string"
    },
    {
      "const": "uns",
      "description": "UNS special sizes.",
      "type": "string"
    },
    {
      "const": "unj",
      "description": "UNJ.",
      "type": "string"
    },
    {
      "const": "npt",
      "description": "NPT.",
      "type": "string"
    },
    {
      "const": "nptf",
      "description": "NPTF.",
      "type": "string"
    },
    {
      "const": "npsm",
      "description": "NPSM.",
      "type": "string"
    },
    {
      "const": "npsl",
      "description": "NPSL.",
      "type": "string"
    },
    {
      "const": "npsh",
      "description": "NPSH.",
      "type": "string"
    },
    {
      "const": "bspp_g",
      "description": "BSPP (G).",
      "type": "string"
    },
    {
      "const": "bspt_r",
      "description": "BSPT (R, Rp, Rc).",
      "type": "string"
    },
    {
      "const": "pg",
      "description": "Pg.",
      "type": "string"
    },
    {
      "const": "acme",
      "description": "Acme.",
      "type": "string"
    },
    {
      "const": "stub_acme",
      "description": "Stub Acme.",
      "type": "string"
    },
    {
      "const": "trapezoidal",
      "description": "Trapezoidal (Tr).",
      "type": "string"
    },
    {
      "const": "square",
      "description": "Square.",
      "type": "string"
    },
    {
      "const": "buttress_metric",
      "description": "Buttress, metric (DIN 513).",
      "type": "string"
    },
    {
      "const": "buttress_inch",
      "description": "Buttress, inch (ANSI B1.9).",
      "type": "string"
    },
    {
      "const": "whitworth_bsw",
      "description": "Whitworth BSW.",
      "type": "string"
    },
    {
      "const": "whitworth_bsf",
      "description": "Whitworth BSF.",
      "type": "string"
    },
    {
      "const": "ba",
      "description": "BA.",
      "type": "string"
    },
    {
      "const": "knuckle",
      "description": "Knuckle (Rd, DIN 405).",
      "type": "string"
    },
    {
      "const": "sti_inch",
      "description": "STI, inch.",
      "type": "string"
    },
    {
      "const": "sti_metric",
      "description": "STI, metric.",
      "type": "string"
    },
    {
      "const": "custom",
      "description": "Custom.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
