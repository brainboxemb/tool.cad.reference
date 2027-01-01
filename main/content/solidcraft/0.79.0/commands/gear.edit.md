{
  "referenceBackend": "solidcraft",
  "referenceCategory": "gear",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "gear.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/gear.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/gear.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/gear.edit.json)

## Input JSON Schema

Change an inserted gear's values and rebuild its teeth in place; the component, its placement and its joints stay. A straight external gear without a built-in bore can keep holes drilled at positions after insertion. If an edit cannot keep them it leaves the design unchanged. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` not specified ` | Yes | The gear's component, by id or name. |  |
| ` backlash ` | ` number \| null ` | No | New backlash in millimetres. | default: ` null `; format: ` "double" ` |
| ` backlash_direction ` | ` string \| null ` | No | \`thinner\`: the backlash is taken off the teeth. \`thicker\`: it is added to them, for a mate that carries the whole clearance. | default: ` null ` |
| ` bore_diameter ` | ` number \| null ` | No | New diameter of the axle hole through an external gear in millimetres; 0 removes it. | default: ` null `; format: ` "double" ` |
| ` bore_offset ` | ` number \| null ` | No | New offset of the axle hole along +X in millimetres. | default: ` null `; format: ` "double" ` |
| ` clearance ` | ` number \| null ` | No | New clearance coefficient from 0 to 0.6 of the module : the roots lie \`module × (1 + clearance - profile\_shift)\` inside the pitch circle. | default: ` null `; minimum: ` 0.0 `; maximum: ` 0.6 `; format: ` "double" ` |
| ` double_helical ` | ` boolean \| null ` | No | Make it a double helical gear (true) or not (false). | default: ` null ` |
| ` face_width ` | ` number \| null ` | No | New thickness along +Z in millimetres. | default: ` null `; format: ` "double" ` |
| ` flank_points ` | ` integer \| null ` | No | New points per flank, 2 to 64. | default: ` null `; minimum: ` 2 `; maximum: ` 64 `; format: ` "uint32" ` |
| ` helix_angle ` | ` number \| null ` | No | New helix angle in degrees, from -45 to 45; 0 makes the teeth straight. | default: ` null `; minimum: ` -45.0 `; maximum: ` 45.0 `; format: ` "double" ` |
| ` internal ` | ` boolean \| null ` | No | Make it an internal gear (true) or an external one (false). | default: ` null ` |
| ` module ` | ` number \| null ` | No | New module in millimetres. | default: ` null `; format: ` "double" ` |
| ` pressure_angle ` | ` number \| null ` | No | New pressure angle in degrees. | default: ` null `; format: ` "double" ` |
| ` profile_shift ` | ` number \| null ` | No | New profile shift coefficient. | default: ` null `; format: ` "double" ` |
| ` rim_thickness ` | ` number \| null ` | No | New ring thickness outside the tooth roots of an internal gear, in millimetres. | default: ` null `; format: ` "double" ` |
| ` teeth ` | ` integer \| null ` | No | New number of teeth, 6 to 1000. | default: ` null `; minimum: ` 6 `; maximum: ` 1000 `; format: ` "uint32" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change an inserted gear's values and rebuild its teeth in place; the component, its placement\nand its joints stay. A straight external gear without a built-in bore can keep holes\ndrilled at positions after insertion. If an edit cannot keep them it leaves the design\nunchanged. One undo step.",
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
      "maximum": 0.6,
      "minimum": 0.0,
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
      "maximum": 64,
      "minimum": 2,
      "type": [
        "integer",
        "null"
      ]
    },
    "helix_angle": {
      "default": null,
      "description": "New helix angle in degrees, from -45 to 45; 0 makes the teeth straight.",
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
      "maximum": 1000,
      "minimum": 6,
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
component: id|name of an inserted gear; module?, teeth?, pressure_angle?, face_width?, profile_shift?, backlash?, flank_points?, clearance?, backlash_direction?, internal?, rim_thickness?, bore_diameter?, bore_offset?, helix_angle?, double_helical? (the values given replace the saved ones) → rebuilds the teeth in place, keeping later holes drilled at a position on a straight external gear without a built-in bore; component, occurrence, name, diameters
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "gear",
  "id": "gear.edit",
  "label": "Edit Gear",
  "panel": "",
  "params": "component: id|name of an inserted gear; module?, teeth?, pressure_angle?, face_width?, profile_shift?, backlash?, flank_points?, clearance?, backlash_direction?, internal?, rim_thickness?, bore_diameter?, bore_offset?, helix_angle?, double_helical? (the values given replace the saved ones) → rebuilds the teeth in place, keeping later holes drilled at a position on a straight external gear without a built-in bore; component, occurrence, name, diameters",
  "ribbon": [
    {
      "group": "Library",
      "in_menu": true,
      "label": "Edit Gear",
      "tab": "Insert"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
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
