{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "model.threads — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-model.threads.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/model.threads.md)

[Current command](../commands/model.threads.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/ModelThread/properties/class ` | **Not present** | `` {"description": "Its tolerance class as written (a Thread's `class`, a tapped hole's `thread_class`), such as\n`6g` or `2B`. Left out when none was given.", "type": ["string", "null"]} `` |
| ` /$defs/ModelThread/properties/form ` | ` {"$ref": "#/$defs/ThreadForm", "description": "Its form."} ` | **Not present** |
| ` /$defs/ModelThread/properties/series ` | **Not present** | ` {"$ref": "#/$defs/ThreadSeries", "description": "Its series in the thread catalogue, by its key."} ` |
| ` /$defs/ModelThread/required ` | ` ["feature", "body", "designation", "major_diameter", "radius", "pitch", "internal", "form", "hand", "starts", "axis_point", "axis", "start", "end"] ` | ` ["feature", "body", "designation", "major_diameter", "radius", "pitch", "internal", "series", "hand", "starts", "axis_point", "axis", "start", "end"] ` |
| ` /$defs/ThreadForm ` | See value pair 5 | See value pair 5 |
| ` /$defs/ThreadSeries ` | See value pair 6 | See value pair 6 |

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
