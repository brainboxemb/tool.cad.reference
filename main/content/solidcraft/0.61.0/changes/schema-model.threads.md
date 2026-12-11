{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "model.threads — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-model.threads.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/model.threads.md)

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
