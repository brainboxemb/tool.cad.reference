{
  "referenceBackend": "solidcraft",
  "referenceCategory": "gear",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "gear.insert",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/gear.insert.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/gear.insert.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/gear.insert.json)

## Input JSON Schema

Insert an involute spur gear, external or internal, as a new component: a tooth outline sketched on the XY plane and extruded along +Z. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` module ` | ` number ` | Yes | Module in millimetres: pitch diameter divided by tooth count. Above 0. | format: ` "double" ` |
| ` teeth ` | ` integer ` | Yes | Number of teeth, 6 to 1000. | minimum: ` 6 `; maximum: ` 1000 `; format: ` "uint32" ` |
| ` backlash ` | ` number \| null ` | No | Backlash in millimetres taken from the tooth thickness on the pitch circle (default 0). | default: ` null `; format: ` "double" ` |
| ` backlash_direction ` | ` string \| null ` | No | \`thinner\` (default): the backlash is taken off the teeth. \`thicker\`: it is added to them, for a mate that carries the whole clearance. | default: ` null ` |
| ` bore_diameter ` | ` number \| null ` | No | External gears only: diameter of an axle hole through the centre in millimetres (default: none). | default: ` null `; format: ` "double" ` |
| ` bore_offset ` | ` number \| null ` | No | External gears only: how far the axle hole's centre is from the gear's centre along +X, in millimetres (default 0). The hole, with this offset, must stay inside 90% of the root circle. | default: ` null `; format: ` "double" ` |
| ` clearance ` | ` number \| null ` | No | Clearance coefficient from 0 to 0.6 of the module (default 0.25): the roots lie \`module × (1 + clearance - profile\_shift)\` inside the pitch circle. | default: ` null `; minimum: ` 0.0 `; maximum: ` 0.6 `; format: ` "double" ` |
| ` double_helical ` | ` boolean \| null ` | No | External helical gears only: two mirrored halves, each half the face width (default false). | default: ` null ` |
| ` face_width ` | ` number \| null ` | No | Thickness of the gear along +Z in millimetres. Above 0 (default: the module times 10). | default: ` null `; format: ` "double" ` |
| ` flank_points ` | ` integer \| null ` | No | Points along each tooth flank, 2 to 64 (default 8). More points follow the involute more closely and build more slowly. | default: ` null `; minimum: ` 2 `; maximum: ` 64 `; format: ` "uint32" ` |
| ` helix_angle ` | ` number \| null ` | No | Helix angle on the pitch circle in degrees, from -45 to 45 (default 0: straight teeth). The teeth turn over the face width; a positive angle is a right-hand helix. | default: ` null `; minimum: ` -45.0 `; maximum: ` 45.0 `; format: ` "double" ` |
| ` internal ` | ` boolean \| null ` | No | An internal gear: a ring whose teeth point inward (default false). Profile shift is not used. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The component's name (default: \`Spur Gear M2 Z20\`, or \`Internal Gear M2 Z40\`). | default: ` null ` |
| ` pressure_angle ` | ` number \| null ` | No | Pressure angle in degrees, above 0 and at most 35 (default 20). | default: ` null `; format: ` "double" ` |
| ` profile_shift ` | ` number \| null ` | No | Profile shift coefficient (default 0). | default: ` null `; format: ` "double" ` |
| ` rim_thickness ` | ` number \| null ` | No | Internal gears only: ring thickness outside the tooth roots in millimetres (default: twice the module). | default: ` null `; format: ` "double" ` |


### Exact Input JSON Schema

```json
{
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
      "maximum": 0.6,
      "minimum": 0.0,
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
      "maximum": 64,
      "minimum": 2,
      "type": [
        "integer",
        "null"
      ]
    },
    "helix_angle": {
      "default": null,
      "description": "Helix angle on the pitch circle in degrees, from -45 to 45 (default 0: straight teeth).\nThe teeth turn over the face width; a positive angle is a right-hand helix.",
      "format": "double",
      "maximum": 45.0,
      "minimum": -45.0,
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
      "maximum": 1000,
      "minimum": 6,
      "type": "integer"
    }
  },
  "required": [
    "module",
    "teeth"
  ],
  "title": "GearInsertParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`gear.insert\` and \`gear.edit\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` base_diameter ` | ` number ` | Yes | Base circle diameter in millimetres. | format: ` "double" ` |
| ` component ` | ` integer ` | Yes | The new component's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The component's name. |  |
| ` occurrence ` | ` integer ` | Yes | Its occurrence's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` pitch_diameter ` | ` number ` | Yes | Pitch diameter in millimetres. | format: ` "double" ` |
| ` root_diameter ` | ` number ` | Yes | Tooth root diameter in millimetres. | format: ` "double" ` |
| ` tip_diameter ` | ` number ` | Yes | Tooth tip diameter in millimetres: the outside of an external gear, the inside of an internal one. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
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
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
module (mm), teeth (6..1000), pressure_angle? (deg, default 20), face_width? (mm), profile_shift?, backlash? (mm), flank_points? (2..64, default 8: the profile accuracy), clearance? (0..0.6 of the module, default 0.25: how far the roots lie below the dedendum line), backlash_direction? (thinner, the default: the backlash comes off the teeth; thicker: it is added, for a mate that carries the clearance), internal? (bool: a ring with its teeth inward; no profile shift), rim_thickness? (mm, internal only, default 2 × module), bore_diameter? (mm, external only: an axle hole), bore_offset? (mm: the hole's centre along +X), helix_angle? (deg, -45..45, default 0: teeth twisted over the face width, positive right-hand), double_helical? (bool, external only: two mirrored halves), name? → component, occurrence, name, pitch/base/tip/root diameters
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "gear",
  "id": "gear.insert",
  "label": "Insert Gear",
  "panel": "INSERT",
  "params": "module (mm), teeth (6..1000), pressure_angle? (deg, default 20), face_width? (mm), profile_shift?, backlash? (mm), flank_points? (2..64, default 8: the profile accuracy), clearance? (0..0.6 of the module, default 0.25: how far the roots lie below the dedendum line), backlash_direction? (thinner, the default: the backlash comes off the teeth; thicker: it is added, for a mate that carries the clearance), internal? (bool: a ring with its teeth inward; no profile shift), rim_thickness? (mm, internal only, default 2 × module), bore_diameter? (mm, external only: an axle hole), bore_offset? (mm: the hole's centre along +X), helix_angle? (deg, -45..45, default 0: teeth twisted over the face width, positive right-hand), double_helical? (bool, external only: two mirrored halves), name? → component, occurrence, name, pitch/base/tip/root diameters",
  "ribbon": [
    {
      "group": "Library",
      "in_menu": true,
      "label": "Insert Gear",
      "tab": "Insert"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
