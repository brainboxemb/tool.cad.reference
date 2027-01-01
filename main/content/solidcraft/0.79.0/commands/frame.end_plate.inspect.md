{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "frame.end_plate.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/frame.end_plate.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/frame.end_plate.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/frame.end_plate.inspect.json)

Inspect Endplate Connector

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes |  |  |
| ` mating_kind ` | ` integer \| null ` | No | The kind of mating face (its place in the reply's \`mating\`) to give scan lines and hole clearances for; none: no kind's. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |


### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef"
    },
    "mating_kind": {
      "default": null,
      "description": "The kind of mating face (its place in the reply's `mating`) to give scan lines and hole\nclearances for; none: no kind's.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "feature"
  ],
  "title": "InspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`frame.end\_plate.inspect\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` beside ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | The faces facing the first end's plates of the nearest body in front of them (up to the plates' larger side away, at most 2000 mm), in plate mm: each region's outline, then its holes. The editor draws them beside the plate. |  |
| ` checks ` | ` array ` of ([` InspectCheck `](#output-json-schema-type-inspectcheck)) | Yes |  |  |
| ` ends ` | ` array ` of ([` InspectEnd `](#output-json-schema-type-inspectend)) | Yes |  |  |
| ` fitting ` | ` array ` of ([` InspectFit `](#output-json-schema-type-inspectfit)) | Yes | The member ends that would fit and are free (at most 256): the editor lights them. |  |
| ` mark ` | ` string ` | Yes |  |  |
| ` mating ` | ` array ` of ([` InspectMating `](#output-json-schema-type-inspectmating)) | Yes | The kinds of mating face, most ends first (none without a Mating Surface). |  |
| ` section ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | The section on the end face in plate mm: the outline first, then its holes. |  |
| ` variant ` | ` string ` | Yes | The profile and the cut the type fits: \`Rect Tube 40x40x3, square cut\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` beside `

- ` Array item ` — ` array ` of (` array ` of (` number `))
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` checks `

- ` Array item ` — [` InspectCheck `](#output-json-schema-type-inspectcheck)

### Structure: ` ends `

- ` Array item ` — [` InspectEnd `](#output-json-schema-type-inspectend)

### Structure: ` fitting `

- ` Array item ` — [` InspectFit `](#output-json-schema-type-inspectfit)

### Structure: ` mating `

- ` Array item ` — [` InspectMating `](#output-json-schema-type-inspectmating)

### Structure: ` section `

- ` Array item ` — ` array ` of (` array ` of (` number `))
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type InspectCheck

` object `

One line of the type's checks; \`level\`: ok, info, warn or err.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` level ` | ` string ` | Yes |  |  |
| ` text ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` kind ` | ` integer \| null ` | No | A Mating Surface line about one kind of mating face: its place in the reply's \`mating\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` mating ` | ` boolean ` | No | A line of the Mating Surface's (not the plates' own). |  |


#### Output JSON Schema type InspectEnd

` object `

One end of the type: its number, the end plate's body (none while the end is skipped) and the face plate's (none without one).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | Yes |  |  |
| ` face_body ` | ` string \| null ` | Yes |  |  |
| ` number ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` turn ` | ` number ` | Yes | How far its plates are turned, in degrees (0: not). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectFit

` object `

A member end face that would fit the type and no Endplate Connector has yet: its body, face index and a point on it, as a pick in the view gives them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectMating

` object `

One kind of mating face, in plate mm. Verdicts: flat, root\_radius, corner\_radius, behind, off, open or proud.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` integer ` | Yes | The holes that aren't clear or shared, and what the plate runs onto. | minimum: ` 0 `; format: ` "uint" ` |
| ` ends ` | ` array ` of (` integer `) | Yes | The ends' numbers. |  |
| ` gap ` | ` number ` | Yes | How far the plate stands off the face. | format: ` "double" ` |
| ` holes ` | ` array ` of ([` InspectMatingHole `](#output-json-schema-type-inspectmatinghole)) | Yes | One per hole of the type. |  |
| ` label ` | ` string ` | Yes | The mating body's profile and the face's role (\`I-Beam 200x200x8 flange\`), else \`face of \<body\>\`. |  |
| ` lines ` | ` array ` of ([` InspectScanLine `](#output-json-schema-type-inspectscanline)) | Yes | The scan lines across the face, each way: only for the kind asked for (\`mating\_kind\`). |  |
| ` outline ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | The face's loops, outer first then its holes, per region. |  |
| ` plate ` | ` array ` of (` string `) | Yes | The verdicts at a grid of points over the plate. |  |
| ` taper ` | ` boolean ` | Yes | A tapered flange: taper washers needed. |  |
| ` thickness ` | ` number ` | Yes | The first wall's thickness. | format: ` "double" ` |
| ` tube ` | ` boolean ` | Yes | A closed section: the holes go through both walls. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectMatingHole

` object `

A mating hole: its state (clear, shared, on\_root, on\_corner, behind, off, no\_partner or overlap) and, when clear on the kind asked for (\`mating\_kind\`), its clearance to the nearest area that isn't flat plate.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` state ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectRun

` object `

A run along a scan line: where it starts (0 at the line's \`from\`, 1 at its \`to\`) and its verdict up to the next run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` number ` | Yes |  | format: ` "double" ` |
| ` verdict ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InspectScanLine

` object `

A scan line from \`from\` to \`to\`, and its runs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` runs ` | ` array ` of ([` InspectRun `](#output-json-schema-type-inspectrun)) | Yes |  |  |
| ` to ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "InspectCheck": {
      "description": "One line of the type's checks; `level`: ok, info, warn or err.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "A Mating Surface line about one kind of mating face: its place in the reply's `mating`.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "level": {
          "type": "string"
        },
        "mating": {
          "description": "A line of the Mating Surface's (not the plates' own).",
          "type": "boolean"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "level",
        "text"
      ],
      "type": "object"
    },
    "InspectEnd": {
      "description": "One end of the type: its number, the end plate's body (none while the end is skipped) and\nthe face plate's (none without one).",
      "properties": {
        "body": {
          "type": [
            "string",
            "null"
          ]
        },
        "face_body": {
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "number": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "turn": {
          "description": "How far its plates are turned, in degrees (0: not).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "number",
        "body",
        "face_body",
        "turn"
      ],
      "type": "object"
    },
    "InspectFit": {
      "description": "A member end face that would fit the type and no Endplate Connector has yet: its body, face\nindex and a point on it, as a pick in the view gives them.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "point": {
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
        "body",
        "index",
        "point"
      ],
      "type": "object"
    },
    "InspectMating": {
      "description": "One kind of mating face, in plate mm. Verdicts: flat, root_radius, corner_radius, behind, off,\nopen or proud.",
      "properties": {
        "conflicts": {
          "description": "The holes that aren't clear or shared, and what the plate runs onto.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "ends": {
          "description": "The ends' numbers.",
          "items": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap": {
          "description": "How far the plate stands off the face.",
          "format": "double",
          "type": "number"
        },
        "holes": {
          "description": "One per hole of the type.",
          "items": {
            "$ref": "#/$defs/InspectMatingHole"
          },
          "type": "array"
        },
        "label": {
          "description": "The mating body's profile and the face's role (`I-Beam 200x200x8 flange`), else `face of <body>`.",
          "type": "string"
        },
        "lines": {
          "description": "The scan lines across the face, each way: only for the kind asked for (`mating_kind`).",
          "items": {
            "$ref": "#/$defs/InspectScanLine"
          },
          "type": "array"
        },
        "outline": {
          "description": "The face's loops, outer first then its holes, per region.",
          "items": {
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
          "type": "array"
        },
        "plate": {
          "description": "The verdicts at a grid of points over the plate.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "taper": {
          "description": "A tapered flange: taper washers needed.",
          "type": "boolean"
        },
        "thickness": {
          "description": "The first wall's thickness.",
          "format": "double",
          "type": "number"
        },
        "tube": {
          "description": "A closed section: the holes go through both walls.",
          "type": "boolean"
        }
      },
      "required": [
        "label",
        "ends",
        "thickness",
        "tube",
        "taper",
        "gap",
        "outline",
        "lines",
        "holes",
        "plate",
        "conflicts"
      ],
      "type": "object"
    },
    "InspectMatingHole": {
      "description": "A mating hole: its state (clear, shared, on_root, on_corner, behind, off, no_partner or\noverlap) and, when clear on the kind asked for (`mating_kind`), its clearance to the nearest\narea that isn't flat plate.",
      "properties": {
        "clearance": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "state": {
          "type": "string"
        }
      },
      "required": [
        "state",
        "clearance"
      ],
      "type": "object"
    },
    "InspectRun": {
      "description": "A run along a scan line: where it starts (0 at the line's `from`, 1 at its `to`) and its\nverdict up to the next run.",
      "properties": {
        "at": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "verdict": {
          "type": "string"
        }
      },
      "required": [
        "at",
        "verdict"
      ],
      "type": "object"
    },
    "InspectScanLine": {
      "description": "A scan line from `from` to `to`, and its runs.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "runs": {
          "items": {
            "$ref": "#/$defs/InspectRun"
          },
          "type": "array"
        },
        "to": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "from",
        "to",
        "runs"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `frame.end_plate.inspect` returns.",
  "properties": {
    "beside": {
      "description": "The faces facing the first end's plates of the nearest body in front of them (up to the\nplates' larger side away, at most 2000 mm), in plate mm: each region's outline, then its\nholes. The editor draws them beside the plate.",
      "items": {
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
      "type": "array"
    },
    "checks": {
      "items": {
        "$ref": "#/$defs/InspectCheck"
      },
      "type": "array"
    },
    "ends": {
      "items": {
        "$ref": "#/$defs/InspectEnd"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fitting": {
      "description": "The member ends that would fit and are free (at most 256): the editor lights them.",
      "items": {
        "$ref": "#/$defs/InspectFit"
      },
      "type": "array"
    },
    "mark": {
      "type": "string"
    },
    "mating": {
      "description": "The kinds of mating face, most ends first (none without a Mating Surface).",
      "items": {
        "$ref": "#/$defs/InspectMating"
      },
      "type": "array"
    },
    "section": {
      "description": "The section on the end face in plate mm: the outline first, then its holes.",
      "items": {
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
      "type": "array"
    },
    "variant": {
      "description": "The profile and the cut the type fits: `Rect Tube 40x40x3, square cut`.",
      "type": "string"
    }
  },
  "required": [
    "mark",
    "variant",
    "section",
    "beside",
    "ends",
    "checks",
    "fitting",
    "mating"
  ],
  "title": "InspectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name of an Endplate Connector, mating_kind?: the kind of mating face (its place in the reply's mating) to give scan lines and hole clearances for (default none: no kind's) → mark, variant (the profile and cut it fits), section: the profile's section where the member meets the end plate (the end face, or behind it for inward plates), in plate mm (outline first, then holes; from the first end that resolves), beside: the faces facing that end's plates of the nearest body in front of them (up to the plates' larger side away, at most 2000 mm, or the plates' thickness into them; each face only where no nearer one hides it), in plate mm (each region's outline, then its holes), ends: [{number, body, face_body, turn}] (body: the end plate's, null while the end is skipped; turn: degrees its plates are turned), checks: [{level: ok|info|warn|err, text, mating?, kind?}], fitting: [{body, index, point}] (member end faces, as the design is now, that would fit and no Endplate Connector has yet; at most 256), mating: [{label, ends, thickness, tube, taper, gap, outline, lines: [{from, to, runs: [{at, verdict}]}], holes: [{state, clearance}], plate: [verdict], conflicts}] (the kinds of mating face, most ends first, in plate mm; verdicts flat|root_radius|corner_radius|behind|off|open|proud; hole states clear|shared|on_root|on_corner|behind|off|no_partner|overlap); a check line of the Mating Surface's has mating: true, and kind when it is about one kind
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "frame.end_plate.inspect",
  "label": "Inspect Endplate Connector",
  "panel": "",
  "params": "feature: id|name of an Endplate Connector, mating_kind?: the kind of mating face (its place in the reply's mating) to give scan lines and hole clearances for (default none: no kind's) → mark, variant (the profile and cut it fits), section: the profile's section where the member meets the end plate (the end face, or behind it for inward plates), in plate mm (outline first, then holes; from the first end that resolves), beside: the faces facing that end's plates of the nearest body in front of them (up to the plates' larger side away, at most 2000 mm, or the plates' thickness into them; each face only where no nearer one hides it), in plate mm (each region's outline, then its holes), ends: [{number, body, face_body, turn}] (body: the end plate's, null while the end is skipped; turn: degrees its plates are turned), checks: [{level: ok|info|warn|err, text, mating?, kind?}], fitting: [{body, index, point}] (member end faces, as the design is now, that would fit and no Endplate Connector has yet; at most 256), mating: [{label, ends, thickness, tube, taper, gap, outline, lines: [{from, to, runs: [{at, verdict}]}], holes: [{state, clearance}], plate: [verdict], conflicts}] (the kinds of mating face, most ends first, in plate mm; verdicts flat|root_radius|corner_radius|behind|off|open|proud; hole states clear|shared|on_root|on_corner|behind|off|no_partner|overlap); a check line of the Mating Surface's has mating: true, and kind when it is about one kind",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
