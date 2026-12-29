{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "parts.fastener — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-parts.fastener.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.fastener.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/family/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/family/description `

**0.75.0**

```json
"The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, pan_head_screw, hex_bolt, hex_nut, hex_nut_thin (ISO 4035; also taken\nas iso_4035),\nwasher, set_screw, dowel_pin, parallel_pin_unhardened (ISO 2338; also taken as iso_2338),\nbearing, hex_bolt_gost, socket_head_cap_screw_gost, set_screw_gost, hex_nut_gost,\nhex_nut_thin_gost, washer_gost, washer_large_gost, dowel_pin_gost, hex_cap_screw_inch,\nhex_nut_inch, washer_sae, washer_uss or washer_narrow (ISO 7092 / DIN 433; also taken as\niso_7092, din_433 or narrow_washer), wood_screw or tee_nut."
```

**0.76.0**

```json
"The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, pan_head_screw, hex_bolt, hex_nut, hex_nut_thin (ISO 4035; also taken\nas iso_4035), hex_nut_flange (ISO 4161; also taken as iso_4161 or flange_nut),\nwasher, set_screw, dowel_pin, parallel_pin_unhardened (ISO 2338; also taken as iso_2338),\nbearing, hex_bolt_gost, socket_head_cap_screw_gost, set_screw_gost, hex_nut_gost,\nhex_nut_thin_gost, washer_gost, washer_large_gost, dowel_pin_gost, hex_cap_screw_inch,\nhex_nut_inch, washer_sae, washer_uss or washer_narrow (ISO 7092 / DIN 433; also taken as\niso_7092, din_433 or narrow_washer), wood_screw or tee_nut."
```

Native metadata comparison only; runtime compatibility is not verified.
