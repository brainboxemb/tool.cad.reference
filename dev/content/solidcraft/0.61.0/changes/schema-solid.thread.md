{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.thread — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-solid.thread.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.thread.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/cone_tip ` | **Not present** | ` {"description": "False keeps the ring older designs cut their chamfered ends with, and so their faces; true\ncuts them as a Chamfer of the threaded rim does. Default: true.", "type": "boolean"} ` |
| ` /properties/series/description ` | See value pair 2 | See value pair 2 |
| ` /properties/tip/description ` | See value pair 3 | See value pair 3 |
| ` /properties/to_bottom ` | See value pair 4 | See value pair 4 |

#### Value pair 2: ` /properties/series/description `

**0.57.0**

```json
"The thread's series, by its key (iso_metric_coarse, iso_metric_fine, mj, unc, unf, unef, un_constant_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp_g, bspt_r, pg, acme, stub_acme, trapezoidal, square, buttress_metric, buttress_inch, whitworth_bsw, whitworth_bsf, ba, knuckle, sti_inch, sti_metric, custom) or the catalogue's name for it (`UNC`, `Whitworth BSW`, `ISO metric coarse (M)`, `Custom`); matching ignores case and surrounding spaces. Without a designation the face is sized from the series' catalogue sizes; with one, the designation must name a thread of the series. custom is a thread off the standards' lists, made from its designation alone (`Custom 10x1.5x60`, `Custom Tr20x2.5`): it lists no sizes, so it needs one. Blank text is the same as left out. Default: the series `designation` names, else iso_metric_coarse."
```

**0.61.0**

```json
"The thread's series, by its key (iso_metric_coarse, iso_metric_fine, mj, unc, unf, unef, un_constant_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp_g, bspt_r, pg, acme, stub_acme, trapezoidal, square, buttress_metric, buttress_inch, whitworth_bsw, whitworth_bsf, ba, knuckle, sti_inch, sti_metric, camera_filter, custom) or the catalogue's name for it (`UNC`, `Whitworth BSW`, `ISO metric coarse (M)`, `Custom`); matching ignores case and surrounding spaces. Without a designation the face is sized from the series' catalogue sizes; with one, the designation must name a thread of the series. custom is a thread off the standards' lists, made from its designation alone (`Custom 10x1.5x60`, `Custom Tr20x2.5`): it lists no sizes, so it needs one. Blank text is the same as left out. Default: the series `designation` names, else iso_metric_coarse."
```

#### Value pair 3: ` /properties/tip/description `

**0.57.0**

```json
"Chamfered ends, on any thread, cosmetic or modelled: on a shaft a chamfered end as in ISO 4753, the last teeth tapering into the cone; in a hole a countersunk entry. none; start (the end the thread starts from, which must be free: not with an `offset`, which starts the thread inside the face); or both (each free end the thread reaches). Default: none."
```

**0.61.0**

```json
"Chamfered ends, on any thread, cosmetic or modelled: on a shaft a chamfered end as in ISO 4753, the last teeth tapering into the cone; in a hole a countersunk entry. none; start (the end the thread starts from, which must be free: not with an `offset`, which starts the thread inside the face); or both (each free end the thread reaches). A modelled thread's chamfered end is the same cut as a Chamfer of that rim after the Thread: the cone trims the thread's first teeth. Default: none."
```

#### Value pair 4: ` /properties/to_bottom `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "A modelled internal thread only (`modeled: true`): at a blind hole's bottom the groove\nruns down to the bottom, its last turn trimmed at the bottom's plane, instead of stopping\nclear of it. A square end only: not with `ease_out`. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/ThreadSeries/oneOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/ThreadSeries/oneOf `

**0.57.0**

```json
[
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
```

**0.61.0**

```json
[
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
    "const": "camera_filter",
    "description": "Camera filter (ISO 1948).",
    "type": "string"
  },
  {
    "const": "custom",
    "description": "Custom.",
    "type": "string"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
