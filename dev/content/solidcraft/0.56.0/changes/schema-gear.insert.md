{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "gear.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-gear.insert.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/gear.insert.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Insert an involute spur gear, external or internal, as a new component: a tooth outline sketched on\nthe XY plane and extruded along +Z. One undo step.",
    "properties": {
      "backlash": {
        "default": null,
        "description": "Backlash in millimetres taken from the tooth thickness on the pitch circle (default 0).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "backlash_direction": {
        "default": null,
        "description": "`thinner` (default): the backlash is taken off the teeth. `thicker`: it is added to them, for a mate that carries the whole clearance.",
        "type": [
          "string",
          "null"
        ]
      },
      "bore_diameter": {
        "default": null,
        "description": "External gears only: diameter of an axle hole through the centre in millimetres (default: none).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "bore_offset": {
        "default": null,
        "description": "External gears only: how far the axle hole's centre is from the gear's centre along +X, in\nmillimetres (default 0). The hole, with this offset, must stay inside 90% of the root circle.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "clearance": {
        "default": null,
        "description": "Clearance coefficient from 0 to 0.6 of the module (default 0.25): the roots lie `module × (1 + clearance - profile_shift)` inside the pitch circle.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "double_helical": {
        "default": null,
        "description": "External helical gears only: two mirrored halves, each half the face width (default false).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "face_width": {
        "default": null,
        "description": "Thickness of the gear along +Z in millimetres. Above 0 (default: the module times 10).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "flank_points": {
        "default": null,
        "description": "Points along each tooth flank, 2 to 64 (default 8). More points follow the involute\nmore closely and build more slowly.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "helix_angle": {
        "default": null,
        "description": "Helix angle on the pitch circle in degrees, from -45 to 45 (default 0: straight teeth).\nThe teeth turn over the face width; a positive angle is a right-hand helix.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "internal": {
        "default": null,
        "description": "An internal gear: a ring whose teeth point inward (default false). Profile shift is not used.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "module": {
        "description": "Module in millimetres: pitch diameter divided by tooth count. Above 0.",
        "format": "double",
        "type": "number"
      },
      "name": {
        "default": null,
        "description": "The component's name (default: `Spur Gear M2 Z20`, or `Internal Gear M2 Z40`).",
        "type": [
          "string",
          "null"
        ]
      },
      "pressure_angle": {
        "default": null,
        "description": "Pressure angle in degrees, above 0 and at most 35 (default 20).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "profile_shift": {
        "default": null,
        "description": "Profile shift coefficient (default 0).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "rim_thickness": {
        "default": null,
        "description": "Internal gears only: ring thickness outside the tooth roots in millimetres (default: twice the module).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "teeth": {
        "description": "Number of teeth, 6 to 1000.",
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "module",
      "teeth"
    ],
    "title": "GearInsertParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `gear.insert` and `gear.edit` return.",
    "properties": {
      "base_diameter": {
        "description": "Base circle diameter in millimetres.",
        "format": "double",
        "type": "number"
      },
      "component": {
        "description": "The new component's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "The component's name.",
        "type": "string"
      },
      "occurrence": {
        "description": "Its occurrence's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "pitch_diameter": {
        "description": "Pitch diameter in millimetres.",
        "format": "double",
        "type": "number"
      },
      "root_diameter": {
        "description": "Tooth root diameter in millimetres.",
        "format": "double",
        "type": "number"
      },
      "tip_diameter": {
        "description": "Tooth tip diameter in millimetres: the outside of an external gear, the inside of an internal one.",
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "component",
      "occurrence",
      "name",
      "pitch_diameter",
      "base_diameter",
      "tip_diameter",
      "root_diameter"
    ],
    "title": "InsertedGear",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
