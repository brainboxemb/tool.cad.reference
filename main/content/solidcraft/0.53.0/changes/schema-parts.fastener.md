{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "parts.fastener — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-parts.fastener.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/parts.fastener.md)

[Current command](../commands/parts.fastener.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /properties/auto_length ` | See value pair 2 | See value pair 2 |
| ` /properties/direction/anyOf ` | ` [{"$ref": "#/$defs/Point3"}, {"type": "null"}] ` | ` [{"$ref": "#/$defs/Direction3"}, {"type": "null"}] ` |
| ` /properties/family/description ` | See value pair 4 | See value pair 4 |
| ` /properties/hardness_class ` | See value pair 5 | See value pair 5 |
| ` /properties/min_engagement_d ` | **Not present** | `` {"default": null, "description": "With `auto_length`: the thread's engagement as a multiple of the nominal diameter\n(above 0, at most 10; default 1.5).", "exclusiveMinimum": 0, "maximum": 10, "type": ["number", "null"]} `` |
| ` /properties/property_class ` | See value pair 7 | See value pair 7 |
| ` /properties/through_bolt ` | **Not present** | `` {"default": null, "description": "With `auto_length`: with no tapped layer, size the screw for a nut (its height) and two\nthread pitches of protrusion (default false).", "type": ["boolean", "null"]} `` |
| ` /properties/washer_thickness_mm ` | See value pair 9 | See value pair 9 |

#### Value pair 1: ` /$defs/Direction3 `

**0.52.0**

Not present.

**0.53.0**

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

#### Value pair 2: ` /properties/auto_length `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "default": null,
  "description": "A screw's length from the stack of its hole (default false; `length` wins when given):\nwith `at`, the coaxial bores under each picked rim are measured (clamped plates with\nclearance holes, then a tapped hole) and the shortest standard length that engages the\ntapped layer by `min_engagement_d` diameters without passing a blind tapped hole's floor\nless two thread pitches (bottoming clearance) is taken. The engagement is capped at the\ntapped layer's depth, with a warning. With no tapped layer and `through_bolt`, it clears a\nnut and two thread pitches.\nWhen nothing fits, the default length stays and `warnings` says why. A boolean rather\nthan `length: \"auto\"`, which `length`'s number contract (shared with `parts.resize`)\nwould refuse.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 4: ` /properties/family/description `

**0.52.0**

```json
"The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, hex_bolt, hex_nut, washer, set_screw, dowel_pin, bearing, hex_bolt_gost,\nsocket_head_cap_screw_gost, set_screw_gost, hex_nut_gost, hex_nut_thin_gost, washer_gost,\nwasher_large_gost, dowel_pin_gost, hex_cap_screw_inch, hex_nut_inch, washer_sae or washer_uss."
```

**0.53.0**

```json
"The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, hex_bolt, hex_nut, washer, set_screw, dowel_pin, bearing, hex_bolt_gost,\nsocket_head_cap_screw_gost, set_screw_gost, hex_nut_gost, hex_nut_thin_gost, washer_gost,\nwasher_large_gost, dowel_pin_gost, hex_cap_screw_inch, hex_nut_inch, washer_sae, washer_uss or\nwasher_narrow (ISO 7092 / DIN 433; also taken as iso_7092, din_433 or narrow_washer)."
```

#### Value pair 5: ` /properties/hardness_class `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "default": null,
  "description": "For an ISO plain washer (`washer`, `washer_narrow`): its hardness class, `200 HV`, `300 HV`\nor `380 HV`, saved as a part property. Left out: none is recorded.",
  "enum": [
    "200 HV",
    "300 HV",
    "380 HV",
    null
  ],
  "type": [
    "string",
    "null"
  ]
}
```

#### Value pair 7: ` /properties/property_class `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "default": null,
  "description": "For a screw or bolt: its property class (ISO 898-1), saved as a part property. A washer\nof 200 HV under a screw of 10.9 or 12.9 makes the insert warn.",
  "enum": [
    "4.6",
    "4.8",
    "5.6",
    "5.8",
    "6.8",
    "8.8",
    "9.8",
    "10.9",
    "12.9",
    null
  ],
  "type": [
    "string",
    "null"
  ]
}
```

#### Value pair 9: ` /properties/washer_thickness_mm `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "default": null,
  "description": "With `auto_length`: the thickness in mm of washers under the head that are NOT placed in\nthe model (0 to 100, default 0). A pick on a placed washer already counts it, and this is\nthen ignored with a warning.",
  "format": "double",
  "maximum": 100.0,
  "minimum": 0.0,
  "type": [
    "number",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/hardness_class ` | **Not present** | `` {"description": "The washer's hardness class (`200 HV`, `300 HV` or `380 HV`), when one was given.", "type": ["string", "null"]} `` |
| ` /properties/length_mm ` | See value pair 2 | See value pair 2 |
| ` /properties/property_class ` | **Not present** | ` {"description": "The screw's property class, when one was given.", "type": ["string", "null"]} ` |
| ` /properties/warnings ` | **Not present** | `` {"description": "With `auto_length`: what kept it from a length, or from the engagement asked for.", "items": {"type": "string"}, "type": "array"} `` |

#### Value pair 2: ` /properties/length_mm `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "Non-blocking notes on what was placed: a washer under 300 HV with a screw of property\nclass 10.9 or 12.9. Left out when there are none.\nWith `auto_length`: the length it chose, in mm (left out when none was).",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
