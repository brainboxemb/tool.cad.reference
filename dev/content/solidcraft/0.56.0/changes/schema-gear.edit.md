{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "gear.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-gear.edit.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/gear.edit.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Change an inserted gear's values and rebuild its teeth in place; the component, its placement\nand its joints stay. One undo step.",
    "properties": {
      "backlash": {
        "default": null,
        "description": "New backlash in millimetres.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "backlash_direction": {
        "default": null,
        "description": "`thinner`: the backlash is taken off the teeth. `thicker`: it is added to them, for a mate that carries the whole clearance.",
        "type": [
          "string",
          "null"
        ]
      },
      "bore_diameter": {
        "default": null,
        "description": "New diameter of the axle hole through an external gear in millimetres; 0 removes it.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "bore_offset": {
        "default": null,
        "description": "New offset of the axle hole along +X in millimetres.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "clearance": {
        "default": null,
        "description": "New clearance coefficient from 0 to 0.6 of the module : the roots lie `module × (1 + clearance - profile_shift)` inside the pitch circle.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "component": {
        "description": "The gear's component, by id or name."
      },
      "double_helical": {
        "default": null,
        "description": "Make it a double helical gear (true) or not (false).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "face_width": {
        "default": null,
        "description": "New thickness along +Z in millimetres.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "flank_points": {
        "default": null,
        "description": "New points per flank, 2 to 64.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "helix_angle": {
        "default": null,
        "description": "New helix angle in degrees; 0 makes the teeth straight.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "internal": {
        "default": null,
        "description": "Make it an internal gear (true) or an external one (false).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "module": {
        "default": null,
        "description": "New module in millimetres.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "pressure_angle": {
        "default": null,
        "description": "New pressure angle in degrees.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "profile_shift": {
        "default": null,
        "description": "New profile shift coefficient.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "rim_thickness": {
        "default": null,
        "description": "New ring thickness outside the tooth roots of an internal gear, in millimetres.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "teeth": {
        "default": null,
        "description": "New number of teeth, 6 to 1000.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "component"
    ],
    "title": "GearEditParams",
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
