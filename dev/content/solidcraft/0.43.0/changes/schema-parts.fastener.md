{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "parts.fastener — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-parts.fastener.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/parts.fastener.md)

[Current command](../commands/parts.fastener.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /properties/family/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/family/description `

**0.42.0**

```json
"The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, hex_bolt, hex_nut, washer, set_screw, dowel_pin, bearing, hex_cap_screw_inch,\nhex_nut_inch, washer_sae or washer_uss."
```

**0.43.0**

```json
"The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, hex_bolt, hex_nut, washer, set_screw, dowel_pin, bearing, hex_bolt_gost,\nsocket_head_cap_screw_gost, set_screw_gost, hex_nut_gost, hex_nut_thin_gost, washer_gost,\nwasher_large_gost, dowel_pin_gost, hex_cap_screw_inch, hex_nut_inch, washer_sae or washer_uss."
```

Native metadata comparison only; runtime compatibility is not verified.
