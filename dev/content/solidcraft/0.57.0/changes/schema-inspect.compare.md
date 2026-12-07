{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "inspect.compare — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-inspect.compare.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/inspect.compare.md)

[Current command](../commands/inspect.compare.md)

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/MeasuredBy/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/Region/properties/center/description ` | `` "Its centre of volume, measured with the volume; `null` when it isn't measured." `` | `` "Its centre of volume, measured or sampled with the volume; `null` when it isn't measured." `` |
| ` /$defs/Region/properties/measured_by/description ` | `` "`boolean` when the volume, centre and box were measured on the cut, else `not measured`." `` | `` "`boolean` when measured on the cut, `sampled` when estimated from mesh line sampling after\na cut failure/limit, else `not measured`." `` |
| ` /$defs/Region/properties/not_measured/description ` | `` "Why it isn't measured (the cut couldn't be made, was stopped after 30 s or at its work\nbudget, or wasn't asked for; a body encloses no volume; no piece fell here); `null` when it is." `` | `` "Why it isn't measured (the cut was cancelled or wasn't asked for; a body encloses no volume;\nno piece fell here; or sampling found no volume after a cut failure); `null` when it is." `` |
| ` /$defs/Region/properties/volume_mm3/description ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /$defs/MeasuredBy/oneOf `

**0.56.0**

```json
[
  {
    "const": "boolean",
    "description": "Exactly, on the pieces of the cut that lie there.",
    "type": "string"
  },
  {
    "const": "not measured",
    "description": "Not at all: see `not_measured`.",
    "type": "string"
  }
]
```

**0.57.0**

```json
[
  {
    "const": "boolean",
    "description": "Exactly, on the pieces of the cut that lie there.",
    "type": "string"
  },
  {
    "const": "sampled",
    "description": "Estimated from line sampling through the region's box (when the exact cut failed, ran past\nits work budget, or timed out).",
    "type": "string"
  },
  {
    "const": "not measured",
    "description": "Not at all: see `not_measured`.",
    "type": "string"
  }
]
```

#### Value pair 5: ` /$defs/Region/properties/volume_mm3/description `

**0.56.0**

```json
"Its volume (mm³), measured exactly on the pieces of the cut on its side (a − b or b − a)\nthat lie there; `null` when it isn't measured, never an estimate."
```

**0.57.0**

```json
"Its volume (mm³), measured exactly on the pieces of the cut on its side (a − b or b − a)\nthat lie there, or estimated by sampling (`measured_by: \"sampled\"`) if that cut failed,\nran past its work budget, or timed out; `null` when it isn't measured."
```

Native metadata comparison only; runtime compatibility is not verified.
