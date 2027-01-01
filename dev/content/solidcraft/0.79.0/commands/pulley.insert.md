{
  "referenceBackend": "solidcraft",
  "referenceCategory": "pulley",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "pulley.insert",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/pulley.insert.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/pulley.insert.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/pulley.insert.json)

## Input JSON Schema

Insert a timing-belt pulley as a new component at the origin, its axis along Z. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` profile ` | [` BeltProfile `](#input-json-schema-type-beltprofile) | Yes |  |  |
| ` teeth ` | ` integer ` | Yes | The number of grooves. | minimum: ` 10 `; maximum: ` 200 `; format: ` "uint32" ` |
| ` belt_width ` | ` number \| null ` | No | The belt's width in mm (default 6 for gt2, 9 for htd3m, 15 for htd5m). The toothed part is 1 mm wider so the belt runs free. | default: ` null `; minimum: ` 1.0 `; maximum: ` 100.0 `; format: ` "double" ` |
| ` bore_diameter ` | ` number \| null ` | No | An axle hole's diameter in mm, more than 0 (default: no hole). | default: ` null `; exclusiveMinimum: ` 0 ` |
| ` bore_offset ` | ` number \| null ` | No | The axle hole's centre along +X, in mm (default 0: on the axis). The hole, offset and radius together, must stay at least 0.5 mm inside the grooves' bottoms. | default: ` null `; minimum: ` -160 `; maximum: ` 160 ` |
| ` flanges ` | ` boolean \| null ` | No | A flange at each end to keep the belt on (default true). | default: ` null ` |
| ` name ` | ` string \| null ` | No | The component's name (default: the pulley's, such as \`GT2 Pulley 20T 6mm\`). | default: ` null ` |


### Referenced types

#### Input JSON Schema type BeltProfile

` "gt2" ` \| ` "htd3m" ` \| ` "htd5m" `

The belt profile a pulley fits.

- ` oneOf 1 ` — ` "gt2" `: GT2, 2 mm pitch.
- ` oneOf 2 ` — ` "htd3m" `: HTD 3M, 3 mm pitch.
- ` oneOf 3 ` — ` "htd5m" `: HTD 5M, 5 mm pitch.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "BeltProfile": {
      "description": "The belt profile a pulley fits.",
      "oneOf": [
        {
          "const": "gt2",
          "description": "GT2, 2 mm pitch.",
          "type": "string"
        },
        {
          "const": "htd3m",
          "description": "HTD 3M, 3 mm pitch.",
          "type": "string"
        },
        {
          "const": "htd5m",
          "description": "HTD 5M, 5 mm pitch.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Insert a timing-belt pulley as a new component at the origin, its axis along Z. One undo step.",
  "properties": {
    "belt_width": {
      "default": null,
      "description": "The belt's width in mm (default 6 for gt2, 9 for htd3m, 15 for htd5m). The toothed part is\n1 mm wider so the belt runs free.",
      "format": "double",
      "maximum": 100.0,
      "minimum": 1.0,
      "type": [
        "number",
        "null"
      ]
    },
    "bore_diameter": {
      "default": null,
      "description": "An axle hole's diameter in mm, more than 0 (default: no hole).",
      "exclusiveMinimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "bore_offset": {
      "default": null,
      "description": "The axle hole's centre along +X, in mm (default 0: on the axis). The hole, offset and radius together, must stay at least 0.5 mm inside the grooves' bottoms.",
      "maximum": 160,
      "minimum": -160,
      "type": [
        "number",
        "null"
      ]
    },
    "flanges": {
      "default": null,
      "description": "A flange at each end to keep the belt on (default true).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The component's name (default: the pulley's, such as `GT2 Pulley 20T 6mm`).",
      "type": [
        "string",
        "null"
      ]
    },
    "profile": {
      "$ref": "#/$defs/BeltProfile"
    },
    "teeth": {
      "description": "The number of grooves.",
      "format": "uint32",
      "maximum": 200,
      "minimum": 10,
      "type": "integer"
    }
  },
  "required": [
    "profile",
    "teeth"
  ],
  "title": "PulleyInsertParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`pulley.insert\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The new component's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The component's name. |  |
| ` occurrence ` | ` integer ` | Yes | Its occurrence's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` outside_diameter ` | ` number ` | Yes | Across the lands between the grooves (mm). | format: ` "double" ` |
| ` pitch_diameter ` | ` number ` | Yes | The belt's pitch line: teeth × pitch / π (mm). | format: ` "double" ` |
| ` width ` | ` number ` | Yes | Along Z, flanges included (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `pulley.insert` returns.",
  "properties": {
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
    "outside_diameter": {
      "description": "Across the lands between the grooves (mm).",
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
    "pitch_diameter": {
      "description": "The belt's pitch line: teeth × pitch / π (mm).",
      "format": "double",
      "type": "number"
    },
    "width": {
      "description": "Along Z, flanges included (mm).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "component",
    "occurrence",
    "name",
    "pitch_diameter",
    "outside_diameter",
    "width"
  ],
  "title": "InsertedPulley",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
profile (gt2: 2 mm pitch | htd3m | htd5m), teeth (10..200: the grooves), belt_width? (mm, 1..100, default 6 for gt2, 9 for htd3m, 15 for htd5m; the toothed part is 1 mm wider so the belt runs free), flanges? (bool, default true: a flange at each end), bore_diameter? (mm: an axle hole; none without it), bore_offset? (mm: the hole's centre along +X), name? → component, occurrence, name, pitch_diameter, outside_diameter, width (mm, flanges included)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "gear",
  "id": "pulley.insert",
  "label": "Insert Pulley",
  "panel": "",
  "params": "profile (gt2: 2 mm pitch | htd3m | htd5m), teeth (10..200: the grooves), belt_width? (mm, 1..100, default 6 for gt2, 9 for htd3m, 15 for htd5m; the toothed part is 1 mm wider so the belt runs free), flanges? (bool, default true: a flange at each end), bore_diameter? (mm: an axle hole; none without it), bore_offset? (mm: the hole's centre along +X), name? → component, occurrence, name, pitch_diameter, outside_diameter, width (mm, flanges included)",
  "ribbon": [
    {
      "group": "Library",
      "in_menu": true,
      "label": "Insert Pulley",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
