{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "parts.fastener — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-parts.fastener.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.fastener.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/JointValue ` | See value pair 1 | See value pair 1 |
| ` /properties/family/description ` | See value pair 2 | See value pair 2 |
| ` /properties/offset ` | See value pair 3 | See value pair 3 |
| ` /properties/size/description ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/JointValue `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    {
      "type": "string"
    }
  ],
  "description": "A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as \"width / 2\" or \"30 deg\"."
}
```

#### Value pair 2: ` /properties/family/description `

**0.77.0**

```json
"The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, pan_head_screw, hex_bolt, hex_nut, hex_nut_thin (ISO 4035; also taken\nas iso_4035), hex_nut_flange (ISO 4161; also taken as iso_4161 or flange_nut),\nwasher, set_screw, dowel_pin, parallel_pin_unhardened (ISO 2338; also taken as iso_2338),\nbearing, hex_bolt_gost, socket_head_cap_screw_gost, set_screw_gost, hex_nut_gost,\nhex_nut_thin_gost, washer_gost, washer_large_gost, dowel_pin_gost, hex_cap_screw_inch,\nhex_nut_inch, washer_sae, washer_uss or washer_narrow (ISO 7092 / DIN 433; also taken as\niso_7092, din_433 or narrow_washer), wood_screw or tee_nut."
```

**0.79.0**

```json
"The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, pan_head_screw, hex_bolt, hex_nut, hex_nut_thin (ISO 4035; also taken\nas iso_4035), coupling_nut (DIN 6334; also taken as din_6334),\nhex_nut_flange (ISO 4161; also taken as iso_4161 or flange_nut),\nwasher, set_screw, dowel_pin, parallel_pin_unhardened (ISO 2338; also taken as iso_2338),\nbearing, hex_bolt_gost, socket_head_cap_screw_gost, set_screw_gost, hex_nut_gost,\nhex_nut_thin_gost, washer_gost, washer_large_gost, dowel_pin_gost, hex_cap_screw_inch,\nsocket_head_cap_screw_inch, button_head_cap_screw_inch, countersunk_socket_screw_inch (82°),\nset_screw_cup_inch, hex_nut_inch, machine_screw_nut_inch, washer_sae, washer_uss,\nlock_washer_inch, washer_narrow (ISO 7092 / DIN 433; also taken as iso_7092, din_433 or\nnarrow_washer), washer_large (ISO 7093-1 / DIN 9021; also taken as iso_7093, din_9021 or\nfender_washer), washer_extra_large (ISO 7094; also taken as iso_7094), wood_screw or tee_nut."
```

#### Value pair 3: ` /properties/offset `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/JointValue"
    },
    {
      "type": "null"
    }
  ],
  "description": "With `at` or `picks`: how far each part is moved out of its face along the hole, in mm, negative into the hole.\nIt is its joint's offset, so an expression makes the part follow the parameters it names."
}
```

#### Value pair 4: ` /properties/size/description `

**0.77.0**

```json
"The size, as `parts.library` lists it: `M6`, `608` or `683ZZ` for a bearing, `1/2-13 UNC` for an\ninch screw or nut, `1/2` for an inch washer, `4` for a wood screw. Left out with `at` or\n`picks`: the size the first picked hole was made for."
```

**0.79.0**

```json
"The size, as `parts.library` lists it: `M6`, `M10x1` with one of the size's `fine_pitches`\n(hex_bolt, hex_nut, socket_head_cap_screw), `608` or `683ZZ` for a bearing, `1/2-13 UNC` or\n`#10-32 UNF` for an inch screw or nut, `1/2` or `#10` for an inch washer, `4` for a wood screw. Left out with `at` or\n`picks`: the size the first picked hole was made for."
```

Native metadata comparison only; runtime compatibility is not verified.
