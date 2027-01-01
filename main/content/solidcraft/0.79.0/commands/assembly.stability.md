{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "assembly.stability",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/assembly.stability.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/assembly.stability.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/assembly.stability.json)

## Input JSON Schema

What \`assembly.stability\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` contacts ` | ` array ` of ([` ContactParam `](#input-json-schema-type-contactparam)) | Yes | Where the assembly touches the ground, 2 to 16 contacts: \{occurrence: id\|name, point: \[x,y,z\]\} (a point of that occurrence's own frame, moving with it) or \{point: \[x,y,z\]\} (world, mm). A wheel's contact is its own frame's \[0, 0, −r\]. |  |
| ` payload ` | [` PayloadParam `](#input-json-schema-type-payloadparam) \| ` null ` | No | A payload mass that joins the answer: \{mass\_kg, occurrence?, point\} (the point in that occurrence's own frame when \`occurrence\` is given, else world, mm). |  |
| ` samples ` | ` number \| null ` | No | Samples along the study (3…1000, default the study's steps + 1). | default: ` null `; format: ` "double" ` |
| ` study ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | A motion study: the margin at every sample of it (default: the pose now). |  |


### Structure: ` contacts `

- ` Array item ` — [` ContactParam `](#input-json-schema-type-contactparam)

### Structure: ` payload `

- ` anyOf 1 ` — [` PayloadParam `](#input-json-schema-type-payloadparam)
- ` anyOf 2 ` — ` null `

### Structure: ` study `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ContactParam

` object `

One place the assembly touches the ground.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` point ` | ` array ` of (` number `) | Yes | The contact point, mm: in the occurrence's own frame with \`occurrence\`, world without. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` occurrence ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | The occurrence the contact belongs to: its \`point\` moves with it. |  |


#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type PayloadParam

` object `

A payload mass at a point.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mass_kg ` | ` number ` | Yes | Mass in kg (\> 0). | format: ` "double" ` |
| ` occurrence ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | The occurrence the payload sits on: its \`point\` moves with it. |  |
| ` point ` | ` array \| null ` | No | Where the payload sits, mm: in the occurrence's own frame with \`occurrence\`, world without. | default: ` null `; minItems: ` 3 `; maxItems: ` 3 ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ContactParam": {
      "additionalProperties": false,
      "description": "One place the assembly touches the ground.",
      "properties": {
        "occurrence": {
          "anyOf": [
            {
              "$ref": "#/$defs/IdOrName"
            },
            {
              "type": "null"
            }
          ],
          "description": "The occurrence the contact belongs to: its `point` moves with it."
        },
        "point": {
          "description": "The contact point, mm: in the occurrence's own frame with `occurrence`, world without.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "point"
      ],
      "type": "object"
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "PayloadParam": {
      "additionalProperties": false,
      "description": "A payload mass at a point.",
      "properties": {
        "mass_kg": {
          "description": "Mass in kg (> 0).",
          "format": "double",
          "type": "number"
        },
        "occurrence": {
          "anyOf": [
            {
              "$ref": "#/$defs/IdOrName"
            },
            {
              "type": "null"
            }
          ],
          "description": "The occurrence the payload sits on: its `point` moves with it."
        },
        "point": {
          "default": null,
          "description": "Where the payload sits, mm: in the occurrence's own frame with `occurrence`, world\nwithout.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "mass_kg"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `assembly.stability` takes.",
  "properties": {
    "contacts": {
      "description": "Where the assembly touches the ground, 2 to 16 contacts: {occurrence: id|name, point:\n[x,y,z]} (a point of that occurrence's own frame, moving with it) or {point: [x,y,z]}\n(world, mm). A wheel's contact is its own frame's [0, 0, −r].",
      "items": {
        "$ref": "#/$defs/ContactParam"
      },
      "type": "array"
    },
    "payload": {
      "anyOf": [
        {
          "$ref": "#/$defs/PayloadParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "A payload mass that joins the answer: {mass_kg, occurrence?, point} (the point in that\noccurrence's own frame when `occurrence` is given, else world, mm)."
    },
    "samples": {
      "default": null,
      "description": "Samples along the study (3…1000, default the study's steps + 1).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "study": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "A motion study: the margin at every sample of it (default: the pose now)."
    }
  },
  "required": [
    "contacts"
  ],
  "title": "StabilityParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assembly.stability\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` com ` | ` array ` of (` number `) | Yes | Its centre of mass, payload included, world mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` margin_mm ` | ` number ` | Yes | The shortest distance from the centre of mass to an edge of the polygon, mm: negative when it lies outside. | format: ` "double" ` |
| ` mass_kg ` | ` number ` | Yes | The assembly's mass, payload included, kg. | format: ` "double" ` |
| ` polygon ` | ` array ` of (` array ` of (` number `)) | Yes | The support polygon: the contacts' convex hull, counter-clockwise, ground mm. |  |
| ` stable ` | ` boolean ` | Yes | The centre of mass lies inside the polygon. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` samples ` | ` array ` of ([` StabilitySample `](#output-json-schema-type-stabilitysample)) | No | With a study: the margin at every sample. |  |
| ` tip ` | [` TipInfo `](#output-json-schema-type-tipinfo) \| ` null ` | No | The tilt about the nearest edge that tips the assembly. Omitted when it is already outside, or its centre of mass is not above the contacts. |  |
| ` warnings ` | ` array ` of (` string `) | No | Approximations made (two contacts standing on a line, contacts not level). |  |


### Structure: ` com `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` polygon `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` samples `

- ` Array item ` — [` StabilitySample `](#output-json-schema-type-stabilitysample)

### Structure: ` tip `

- ` anyOf 1 ` — [` TipInfo `](#output-json-schema-type-tipinfo)
- ` anyOf 2 ` — ` null `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type StabilitySample

` object `

The margin at one sample of a study.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` com ` | ` array ` of (` number `) | Yes | The centre of mass at the step, world mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` margin_mm ` | ` number ` | Yes | The margin at the step, mm. | format: ` "double" ` |
| ` stable ` | ` boolean ` | Yes | The centre of mass is inside the polygon at the step. |  |
| ` step ` | ` number ` | Yes | The study step. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TipInfo

` object `

The tilt about an edge that tips the assembly.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` about ` | ` array ` of (` array ` of (` number `)) | Yes | The edge it tips about, ground mm. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` angle_deg ` | ` number ` | Yes | The tilt from vertical that puts the centre of mass over the edge, degrees. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "StabilitySample": {
      "description": "The margin at one sample of a study.",
      "properties": {
        "com": {
          "description": "The centre of mass at the step, world mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "margin_mm": {
          "description": "The margin at the step, mm.",
          "format": "double",
          "type": "number"
        },
        "stable": {
          "description": "The centre of mass is inside the polygon at the step.",
          "type": "boolean"
        },
        "step": {
          "description": "The study step.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "step",
        "com",
        "margin_mm",
        "stable"
      ],
      "type": "object"
    },
    "TipInfo": {
      "description": "The tilt about an edge that tips the assembly.",
      "properties": {
        "about": {
          "description": "The edge it tips about, ground mm.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "angle_deg": {
          "description": "The tilt from vertical that puts the centre of mass over the edge, degrees.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "about",
        "angle_deg"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `assembly.stability` returns.",
  "properties": {
    "com": {
      "description": "Its centre of mass, payload included, world mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "margin_mm": {
      "description": "The shortest distance from the centre of mass to an edge of the polygon, mm: negative\nwhen it lies outside.",
      "format": "double",
      "type": "number"
    },
    "mass_kg": {
      "description": "The assembly's mass, payload included, kg.",
      "format": "double",
      "type": "number"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "polygon": {
      "description": "The support polygon: the contacts' convex hull, counter-clockwise, ground mm.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "samples": {
      "description": "With a study: the margin at every sample.",
      "items": {
        "$ref": "#/$defs/StabilitySample"
      },
      "type": "array"
    },
    "stable": {
      "description": "The centre of mass lies inside the polygon.",
      "type": "boolean"
    },
    "tip": {
      "anyOf": [
        {
          "$ref": "#/$defs/TipInfo"
        },
        {
          "type": "null"
        }
      ],
      "description": "The tilt about the nearest edge that tips the assembly. Omitted when it is already\noutside, or its centre of mass is not above the contacts."
    },
    "warnings": {
      "description": "Approximations made (two contacts standing on a line, contacts not level).",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "mass_kg",
    "com",
    "polygon",
    "margin_mm",
    "stable"
  ],
  "title": "StabilityResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
contacts: [{occurrence: id|name, point: [x,y,z]} (a point of that occurrence's own frame, moving with it — a wheel's contact is its own [0, 0, −r]) or {point: [x,y,z]} (world, mm)], 2 to 16 of them; study?: id|name (a motion study: the margin at every sample of it, default the pose now); samples?: 3…1000 along the study (default the study's steps + 1); payload?: {mass_kg (> 0), occurrence?: id|name, point: [x,y,z]} (a mass that joins the answer, its point in that occurrence's own frame with `occurrence`, else world, mm) → mass_kg (payload included), com [x,y,z] (world mm), polygon [[x,y]…] (the contacts' convex hull, counter-clockwise, ground mm), margin_mm (the shortest distance from the centre of mass to an edge of the polygon, negative outside), stable (the centre of mass lies inside), tip? (the tilt from vertical about the nearest edge that tips it, degrees: omitted when already outside or the centre of mass is not above the contacts), samples (with a study: {step, com, margin_mm, stable} at every sample), warnings. Read-only: the design does not move
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "assembly.stability",
  "label": "Stability",
  "panel": "",
  "params": "contacts: [{occurrence: id|name, point: [x,y,z]} (a point of that occurrence's own frame, moving with it — a wheel's contact is its own [0, 0, −r]) or {point: [x,y,z]} (world, mm)], 2 to 16 of them; study?: id|name (a motion study: the margin at every sample of it, default the pose now); samples?: 3…1000 along the study (default the study's steps + 1); payload?: {mass_kg (> 0), occurrence?: id|name, point: [x,y,z]} (a mass that joins the answer, its point in that occurrence's own frame with `occurrence`, else world, mm) → mass_kg (payload included), com [x,y,z] (world mm), polygon [[x,y]…] (the contacts' convex hull, counter-clockwise, ground mm), margin_mm (the shortest distance from the centre of mass to an edge of the polygon, negative outside), stable (the centre of mass lies inside), tip? (the tilt from vertical about the nearest edge that tips it, degrees: omitted when already outside or the centre of mass is not above the contacts), samples (with a study: {step, com, margin_mm, stable} at every sample), warnings. Read-only: the design does not move",
  "ribbon": [],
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
