{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parts.fastener — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parts.fastener.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.fastener.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/MoveMatrix ` | See value pair 1 | See value pair 1 |
| ` /$defs/PartPlacement ` | See value pair 2 | See value pair 2 |
| ` /description ` | `` "Insert a standard part as a new component: seated in holes with a rigid joint each (`at`),\nplaced at a point (`point`), or at the origin. One undo step." `` | `` "Insert a standard part as a new component: seated in holes with a rigid joint each (`at`),\nplaced at a point (`point`) or at many (`placements`), or at the origin. One undo step." `` |
| ` /properties/family/description ` | See value pair 4 | See value pair 4 |
| ` /properties/flip/description ` | `` "Turn the part over from the way it is placed: with `at`, head into the material and shank\nout of the face; with `point`, its +Z against `direction` (default false)." `` | `` "Turn the part over from the way it is placed: with `at`, head into the material and shank\nout of the face; with `point`, its +Z against `direction`; with `placements`, each turned\nover about its own X axis, its +X kept (default false)." `` |
| ` /properties/grade ` | See value pair 6 | See value pair 6 |
| ` /properties/length/description ` | ` "For screws, bolts, set screws and pins: the length in mm, inch parts too (default: a standard length near 2.5 diameters)." ` | ` "For screws, bolts, set screws, pins and wood screws: the length in mm, inch parts too (default: a standard length near 2.5 diameters); for a tee nut, its overall height, one of its size's (default: the lowest)." ` |
| ` /properties/parent ` | **Not present** | `` {"default": null, "description": "The component the new part goes inside, by id or name (default: the active component).\nIts placements (`point`, `placements`) are in this component's frame.", "type": ["number", "string", "null"]} `` |
| ` /properties/placements ` | See value pair 9 | See value pair 9 |
| ` /properties/size/default ` | **Not present** | ` null ` |
| ` /properties/size/description ` | See value pair 11 | See value pair 11 |
| ` /properties/size/type ` | ` "string" ` | ` ["string", "null"] ` |
| ` /required ` | ` ["family", "size"] ` | ` ["family"] ` |

#### Value pair 1: ` /$defs/MoveMatrix `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "items": {
        "type": "number"
      },
      "maxItems": 12,
      "minItems": 12,
      "type": "array"
    },
    {
      "items": {
        "type": "number"
      },
      "maxItems": 16,
      "minItems": 16,
      "type": "array"
    },
    {
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 3,
      "type": "array"
    }
  ],
  "description": "A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4."
}
```

#### Value pair 2: ` /$defs/PartPlacement `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "One free pose of `parts.insert`'s `placements`: `point` with `direction?` and `x_axis?`, or a\n`matrix`, in the parent component's frame.",
  "properties": {
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction3"
        },
        {
          "type": "null"
        }
      ],
      "description": "The way the part's +Z points, from the shank's tip toward the head (default `[0, 0, 1]`);\nnon-zero."
    },
    "matrix": {
      "anyOf": [
        {
          "$ref": "#/$defs/MoveMatrix"
        },
        {
          "type": "null"
        }
      ],
      "description": "Instead of `point`, `direction` and `x_axis`: the whole pose as a rigid row-major 3x4 or\n4x4 matrix, as `occurrence.move`'s `to_matrix` takes it."
    },
    "point": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the part's seating plane's centre (its origin) goes."
    },
    "x_axis": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction3"
        },
        {
          "type": "null"
        }
      ],
      "description": "The way the part's +X points, which sets its turn about `direction` (only its part across\n`direction` counts; not parallel to it). Default: the shortest turn from +Z to\n`direction`, as `point` places a single part."
    }
  },
  "type": "object"
}
```

#### Value pair 4: ` /properties/family/description `

**0.61.0**

```json
"The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, hex_bolt, hex_nut, washer, set_screw, dowel_pin, bearing, hex_bolt_gost,\nsocket_head_cap_screw_gost, set_screw_gost, hex_nut_gost, hex_nut_thin_gost, washer_gost,\nwasher_large_gost, dowel_pin_gost, hex_cap_screw_inch, hex_nut_inch, washer_sae, washer_uss or\nwasher_narrow (ISO 7092 / DIN 433; also taken as iso_7092, din_433 or narrow_washer)."
```

**0.73.0**

```json
"The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, pan_head_screw, hex_bolt, hex_nut, hex_nut_thin (ISO 4035; also taken\nas iso_4035),\nwasher, set_screw, dowel_pin, parallel_pin_unhardened (ISO 2338; also taken as iso_2338),\nbearing, hex_bolt_gost, socket_head_cap_screw_gost, set_screw_gost, hex_nut_gost,\nhex_nut_thin_gost, washer_gost, washer_large_gost, dowel_pin_gost, hex_cap_screw_inch,\nhex_nut_inch, washer_sae, washer_uss or washer_narrow (ISO 7092 / DIN 433; also taken as\niso_7092, din_433 or narrow_washer), wood_screw or tee_nut."
```

#### Value pair 6: ` /properties/grade `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "The material it is made in, one of the family's own (`materials` in `parts.library`: `8.8`,\n`10.9`, `12.9`, `A2`, `A4`, `Aluminium` for a threaded part and a washer, `Steel`, `A1`,\n`A4` for a pin), saved as a part property and added to the name the insert gives it\n(`Socket Head Cap Screw M3x20 A2`). Left out: the name keeps to the size.",
  "type": [
    "string",
    "null"
  ]
}
```

#### Value pair 9: ` /properties/placements `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Many free poses at once: one component, placed once per item (at most 1000), with no\njoints, in the parent component's frame. Each item is `{point, direction?, x_axis?}` or\n`{matrix}`. Not with `at`, `picks`, `point` or `direction`.",
  "items": {
    "$ref": "#/$defs/PartPlacement"
  },
  "maxItems": 1000,
  "minItems": 1,
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 11: ` /properties/size/description `

**0.61.0**

```json
"The size, as `parts.library` lists it: `M6`, `608` for a bearing, `1/2-13 UNC` for an\ninch screw or nut, `1/2` for an inch washer."
```

**0.73.0**

```json
"The size, as `parts.library` lists it: `M6`, `608` or `683ZZ` for a bearing, `1/2-13 UNC` for an\ninch screw or nut, `1/2` for an inch washer, `4` for a wood screw. Left out with `at` or\n`picks`: the size the first picked hole was made for."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/grade ` | **Not present** | ` {"description": "The material it was made in, when one was given.", "type": ["string", "null"]} ` |
| ` /properties/occurrences/description ` | `` "With `at`: an occurrence per hole, in pick order." `` | `` "With `at` or `picks`: an occurrence per hole, in pick order; with `placements`: one per\nplacement, in order." `` |
| ` /properties/size ` | **Not present** | ` {"description": "The size it was made in.", "type": "string"} ` |
| ` /required ` | ` ["component", "occurrence", "name"] ` | ` ["component", "occurrence", "size", "name"] ` |

Native metadata comparison only; runtime compatibility is not verified.
