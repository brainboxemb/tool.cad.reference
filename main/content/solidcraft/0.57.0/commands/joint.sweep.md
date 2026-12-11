{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "joint.sweep",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/joint.sweep.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/joint.sweep.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/joint.sweep.json)

## Input JSON Schema

Drive one value of a joint from \`from\` toward \`to\` on a copy of the design, and stop at the first contact between the parts checked (bisected to \`refine\`), where a closed loop can't close, or at a limit. Closed loops follow; contact sets don't stop it. The design is not changed unless \`apply\` is true.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | [` JointValue `](#input-json-schema-type-jointvalue) | Yes | Where the sweep starts. |  |
| ` joint ` | [` JointRef `](#input-json-schema-type-jointref) | Yes |  |  |
| ` to ` | [` JointValue `](#input-json-schema-type-jointvalue) | Yes | Where the sweep heads. |  |
| ` against ` | ` array \| null ` | No | The parts that stay: each of \`occurrences\` is checked only against these. |  |
| ` apply ` | ` boolean \| null ` | No | Leave the design where the sweep stopped, in one undo step. Default: false: the design is not changed. | default: ` null ` |
| ` budget_s ` | ` number \| null ` | No | Seconds the sweep may take (above 0, at most 86400): past them it stops and returns what it found, \`stopped\_by\` \`budget\`, and its work is then not capped. Default: no time budget; the work caps (4096 samples, 64 bisection steps, 500 million triangle tests) stop it the same way. | default: ` null `; maximum: ` 86400.0 `; exclusiveMinimum: ` 0 ` |
| ` contact_sets ` | ` boolean \| null ` | No | Check the pairs of the design's contact sets instead (not with \`occurrences\`). | default: ` null ` |
| ` exclude_pairs ` | ` array \| null ` | No | Pairs left out, such as a pin in its hole: \`\[a, b\]\`, each an occurrence's id or name; a pair of bodies is left out when one is under \`a\` and the other under \`b\`. Default: none. |  |
| ` index ` | ` integer \| null ` | No | Which value (0 for a revolute's angle). Default: 0. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrences ` | ` array ` of ([` PartRef `](#input-json-schema-type-partref)) | No | The parts checked against each other. Default: every occurrence. |  |
| ` refine ` | ` number \| null ` | No | mm: the first contact is bisected until no part moves more than this between the last clear value and the touching one (above 0, at most 1000). Default: 0.01. | default: ` null `; maximum: ` 1000.0 `; exclusiveMinimum: ` 0 ` |
| ` report_gaps ` | ` boolean \| null ` | No | Report the nearest gap at every sample, and the nearest each part came to another (\`min\_gap\`). Default: false. | default: ` null ` |
| ` step ` | ` number \| null ` | No | Between samples, in the value's unit (degrees for angles, mm for distances; above 0, at most 1e9). Default: fine enough that no part passes through another between two. | default: ` null `; maximum: ` 1000000000.0 `; exclusiveMinimum: ` 0 ` |


### Structure: ` against `

- ` Array item ` — [` PartRef `](#input-json-schema-type-partref)

### Structure: ` exclude_pairs `

- ` Array item ` — ` array ` of ([` PartRef `](#input-json-schema-type-partref)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` PartRef `](#input-json-schema-type-partref)

### Structure: ` occurrences `

- ` Array item ` — [` PartRef `](#input-json-schema-type-partref)

### Referenced types

#### Input JSON Schema type JointRef

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type JointValue

` number \| string `

A joint value: a number, in degrees for an angle and in mm for a distance, smaller than 1e9 in size, or an expression (\`"90 deg"\`, \`"Opening"\`). exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `


#### Input JSON Schema type PartRef

` number \| string `

An occurrence's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "JointRef": {
      "description": "A joint's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "JointValue": {
      "description": "A joint value: a number, in degrees for an angle and in mm for a distance, smaller than 1e9 in size, or an expression (`\"90 deg\"`, `\"Opening\"`).",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": [
        "number",
        "string"
      ]
    },
    "PartRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Drive one value of a joint from `from` toward `to` on a copy of the design, and stop at the\nfirst contact between the parts checked (bisected to `refine`), where a closed loop can't\nclose, or at a limit. Closed loops follow; contact sets don't stop it. The design is not\nchanged unless `apply` is true.",
  "properties": {
    "against": {
      "description": "The parts that stay: each of `occurrences` is checked only against these.",
      "items": {
        "$ref": "#/$defs/PartRef"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "apply": {
      "default": null,
      "description": "Leave the design where the sweep stopped, in one undo step. Default: false: the design\nis not changed.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "budget_s": {
      "default": null,
      "description": "Seconds the sweep may take (above 0, at most 86400): past them it stops and returns what\nit found, `stopped_by` `budget`, and its work is then not capped. Default: no time budget;\nthe work caps (4096 samples, 64 bisection steps, 500 million triangle tests) stop it the\nsame way.",
      "exclusiveMinimum": 0,
      "maximum": 86400.0,
      "type": [
        "number",
        "null"
      ]
    },
    "contact_sets": {
      "default": null,
      "description": "Check the pairs of the design's contact sets instead (not with `occurrences`).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "exclude_pairs": {
      "description": "Pairs left out, such as a pin in its hole: `[a, b]`, each an occurrence's id or name; a\npair of bodies is left out when one is under `a` and the other under `b`. Default: none.",
      "items": {
        "items": {
          "$ref": "#/$defs/PartRef"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "from": {
      "$ref": "#/$defs/JointValue",
      "description": "Where the sweep starts."
    },
    "index": {
      "default": null,
      "description": "Which value (0 for a revolute's angle). Default: 0.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "joint": {
      "$ref": "#/$defs/JointRef"
    },
    "occurrences": {
      "description": "The parts checked against each other. Default: every occurrence.",
      "items": {
        "$ref": "#/$defs/PartRef"
      },
      "type": "array"
    },
    "refine": {
      "default": null,
      "description": "mm: the first contact is bisected until no part moves more than this between the last\nclear value and the touching one (above 0, at most 1000). Default: 0.01.",
      "exclusiveMinimum": 0,
      "maximum": 1000.0,
      "type": [
        "number",
        "null"
      ]
    },
    "report_gaps": {
      "default": null,
      "description": "Report the nearest gap at every sample, and the nearest each part came to another\n(`min_gap`). Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "step": {
      "default": null,
      "description": "Between samples, in the value's unit (degrees for angles, mm for distances; above 0, at\nmost 1e9). Default: fine enough that no part passes through another between two.",
      "exclusiveMinimum": 0,
      "maximum": 1000000000.0,
      "type": [
        "number",
        "null"
      ]
    },
    "to": {
      "$ref": "#/$defs/JointValue",
      "description": "Where the sweep heads."
    }
  },
  "required": [
    "joint",
    "from",
    "to"
  ],
  "title": "SweepParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.sweep\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` applied ` | ` boolean ` | Yes | Whether the design was left where the sweep stopped (\`apply\`, and it moved). |  |
| ` budget_exceeded ` | ` boolean ` | Yes | Whether a budget ran out before the sweep was done. |  |
| ` budget_ran_out ` | ` string \| null ` | Yes | Which: \`time\`, \`samples\`, \`bisections\` (the contact is reported but not refined to \`refine\`), \`intersections\` or \`work\`; \`null\`: none. |  |
| ` budget_s ` | ` number \| null ` | Yes | The time budget asked for, in seconds, or \`null\`. | format: ` "double" ` |
| ` from ` | ` number ` | Yes |  | format: ` "double" ` |
| ` gap_method ` | ` string ` | Yes | \`mesh\`: distances between the parts' tessellations. |  |
| ` gap_tolerance_mm ` | ` number ` | Yes | How far those can be off: 0 when every face is flat. | format: ` "double" ` |
| ` index ` | ` integer ` | Yes | Which value was swept. | minimum: ` 0 `; format: ` "uint" ` |
| ` joint ` | ` integer ` | Yes | The joint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` pairs ` | ` integer ` | Yes | How many pairs of parts were checked. | minimum: ` 0 `; format: ` "uint" ` |
| ` refine_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` samples ` | ` array ` of ([` SweepSample `](#output-json-schema-type-sweepsample)) | Yes | The values tested, \`from\` excluded, before the bisection. |  |
| ` stopped_at ` | ` number \| null ` | Yes | The last value clear of contact, or where a loop, limit or budget stopped it; \`null\`: it reached \`to\`. | format: ` "double" ` |
| ` stopped_by ` | [` Stop `](#output-json-schema-type-stop) \| ` null ` | Yes | What stopped it (two parts touching, a loop, a limit or a budget), or \`null\`. |  |
| ` to ` | ` number ` | Yes |  | format: ` "double" ` |
| ` touching_at_start ` | ` array ` of (` array ` of (` string `)) | Yes | Pairs of parts touching at \`from\`, such as parts joined face to face: they stop it only once they pass into each other deeper than they start. |  |
| ` touching_parts ` | ` array ` of (` array ` of ([` PartPlace `](#output-json-schema-type-partplace))) | Yes | Where the bodies of each of \`touching\_at\_start\` sit, in the same order. |  |
| ` unit ` | ` string ` | Yes | \`deg\` for an angle, \`mm\` for a distance: the unit of \`from\`, \`to\`, \`stopped\_at\` and the samples. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` min_gap ` | ` object \| null ` | No | With \`report\_gaps\` only: by part name, the nearest it came to another. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` samples `

- ` Array item ` — [` SweepSample `](#output-json-schema-type-sweepsample)

### Structure: ` stopped_by `

- ` anyOf 1 ` — [` Stop `](#output-json-schema-type-stop)
- ` anyOf 2 ` — ` null `

### Structure: ` touching_at_start `

- ` Array item ` — ` array ` of (` string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` string `

### Structure: ` touching_parts `

- ` Array item ` — ` array ` of ([` PartPlace `](#output-json-schema-type-partplace)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` PartPlace `](#output-json-schema-type-partplace)

### Referenced types

#### Output JSON Schema type NearestGap

` object `

The nearest one part came to another along the sweep.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at_value ` | ` number ` | Yes | The joint value where it was, in \`unit\`. | format: ` "double" ` |
| ` mm ` | ` number ` | Yes | The gap, in mm. | format: ` "double" ` |
| ` to ` | ` string ` | Yes | The other part. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PartPlace

` object `

Where a body of a reported pair sits in the assembly: in an assembly of copies, which copy.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` string ` | Yes | The component the body is in ("" at the top level). |  |
| ` path ` | ` array ` of (` string `) | Yes | The occurrences it is placed through, from the top: their names. |  |
| ` path_ids ` | ` array ` of (` integer `) | Yes | The same occurrences' ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Stop

` object ` \| [` Why `](#output-json-schema-type-why)

What stopped one side of a sweep.

- ` anyOf 1 ` — ` object `: Two parts touch.
    - ` a ` — ` string ` (required in this object)
    - ` a_part ` — [` PartPlace `](#output-json-schema-type-partplace) (required in this object): Where \`a\`'s touching body sits in the assembly.
    - ` at ` — ` array ` of (` number `) (required in this object): Where they touch (world, mm). minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` b ` — ` string ` (required in this object)
    - ` b_part ` — [` PartPlace `](#output-json-schema-type-partplace) (required in this object): Where \`b\`'s touching body sits in the assembly.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` anyOf 2 ` — [` Why `](#output-json-schema-type-why): \`loop\`: a closed loop can no longer close; \`limit\`: the limit of another of the joint's values, or of another joint through a motion link; \`turn\`: no contact within one turn, so the side is a turn from the other; \`range\`: no contact within the parts' reach (a distance), so the side has no limit; \`budget\`: a time or work budget ran out first, so the side is the last value checked clear.

#### Output JSON Schema type SweepSample

` object `

One sample of the sweep.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` value ` | ` number ` | Yes | The joint value, in \`unit\`. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` min_gap_mm ` | ` number \| null ` | No | The smallest gap between two parts checked, in mm, or \`null\` when no two come near. | format: ` "double" ` |
| ` pair ` | ` array \| null ` | No | The two parts with that gap, or \`null\`. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` parts ` | ` array \| null ` | No | Where those two parts' bodies sit in the assembly, or \`null\`. | minItems: ` 2 `; maxItems: ` 2 ` |


#### Output JSON Schema type Why

` string `

Why a side stopped short of contact. enum: ` ["loop", "limit", "turn", "range", "budget"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "NearestGap": {
      "description": "The nearest one part came to another along the sweep.",
      "properties": {
        "at_value": {
          "description": "The joint value where it was, in `unit`.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "mm": {
          "description": "The gap, in mm.",
          "format": "double",
          "type": "number"
        },
        "to": {
          "description": "The other part.",
          "type": "string"
        }
      },
      "required": [
        "mm",
        "at_value",
        "to"
      ],
      "type": "object"
    },
    "PartPlace": {
      "description": "Where a body of a reported pair sits in the assembly: in an assembly of copies, which copy.",
      "properties": {
        "component": {
          "description": "The component the body is in (\"\" at the top level).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The occurrences it is placed through, from the top: their names.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path_ids": {
          "description": "The same occurrences' ids.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "component",
        "path",
        "path_ids"
      ],
      "type": "object"
    },
    "Stop": {
      "anyOf": [
        {
          "description": "Two parts touch.",
          "properties": {
            "a": {
              "type": "string"
            },
            "a_part": {
              "$ref": "#/$defs/PartPlace",
              "description": "Where `a`'s touching body sits in the assembly."
            },
            "at": {
              "description": "Where they touch (world, mm).",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "b": {
              "type": "string"
            },
            "b_part": {
              "$ref": "#/$defs/PartPlace",
              "description": "Where `b`'s touching body sits in the assembly."
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "a",
            "b",
            "at",
            "a_part",
            "b_part"
          ],
          "type": "object"
        },
        {
          "$ref": "#/$defs/Why",
          "description": "`loop`: a closed loop can no longer close; `limit`: the limit of another of the joint's\nvalues, or of another joint through a motion link; `turn`: no contact within one turn, so the side is a turn from the other;\n`range`: no contact within the parts' reach (a distance), so the side has no limit;\n`budget`: a time or work budget ran out first, so the side is the last value checked clear."
        }
      ],
      "description": "What stopped one side of a sweep."
    },
    "SweepSample": {
      "description": "One sample of the sweep.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "min_gap_mm": {
          "description": "The smallest gap between two parts checked, in mm, or `null` when no two come near.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "pair": {
          "description": "The two parts with that gap, or `null`.",
          "items": {
            "type": "string"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "parts": {
          "description": "Where those two parts' bodies sit in the assembly, or `null`.",
          "items": {
            "$ref": "#/$defs/PartPlace"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "value": {
          "description": "The joint value, in `unit`.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value"
      ],
      "type": "object"
    },
    "Why": {
      "description": "Why a side stopped short of contact.",
      "enum": [
        "loop",
        "limit",
        "turn",
        "range",
        "budget"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.sweep` returns.",
  "properties": {
    "applied": {
      "description": "Whether the design was left where the sweep stopped (`apply`, and it moved).",
      "type": "boolean"
    },
    "budget_exceeded": {
      "description": "Whether a budget ran out before the sweep was done.",
      "type": "boolean"
    },
    "budget_ran_out": {
      "description": "Which: `time`, `samples`, `bisections` (the contact is reported but not refined to\n`refine`), `intersections` or `work`; `null`: none.",
      "type": [
        "string",
        "null"
      ]
    },
    "budget_s": {
      "description": "The time budget asked for, in seconds, or `null`.",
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
    "from": {
      "format": "double",
      "type": "number"
    },
    "gap_method": {
      "description": "`mesh`: distances between the parts' tessellations.",
      "type": "string"
    },
    "gap_tolerance_mm": {
      "description": "How far those can be off: 0 when every face is flat.",
      "format": "double",
      "type": "number"
    },
    "index": {
      "description": "Which value was swept.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "joint": {
      "description": "The joint's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "min_gap": {
      "additionalProperties": {
        "$ref": "#/$defs/NearestGap"
      },
      "description": "With `report_gaps` only: by part name, the nearest it came to another.",
      "type": [
        "object",
        "null"
      ]
    },
    "name": {
      "type": "string"
    },
    "pairs": {
      "description": "How many pairs of parts were checked.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "refine_mm": {
      "format": "double",
      "type": "number"
    },
    "samples": {
      "description": "The values tested, `from` excluded, before the bisection.",
      "items": {
        "$ref": "#/$defs/SweepSample"
      },
      "type": "array"
    },
    "stopped_at": {
      "description": "The last value clear of contact, or where a loop, limit or budget stopped it; `null`: it\nreached `to`.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "stopped_by": {
      "anyOf": [
        {
          "$ref": "#/$defs/Stop"
        },
        {
          "type": "null"
        }
      ],
      "description": "What stopped it (two parts touching, a loop, a limit or a budget), or `null`."
    },
    "to": {
      "format": "double",
      "type": "number"
    },
    "touching_at_start": {
      "description": "Pairs of parts touching at `from`, such as parts joined face to face: they stop it only\nonce they pass into each other deeper than they start.",
      "items": {
        "items": {
          "type": "string"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "touching_parts": {
      "description": "Where the bodies of each of `touching_at_start` sit, in the same order.",
      "items": {
        "items": {
          "$ref": "#/$defs/PartPlace"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "unit": {
      "description": "`deg` for an angle, `mm` for a distance: the unit of `from`, `to`, `stopped_at` and the\nsamples.",
      "type": "string"
    }
  },
  "required": [
    "joint",
    "name",
    "index",
    "unit",
    "from",
    "to",
    "stopped_at",
    "stopped_by",
    "samples",
    "refine_mm",
    "gap_method",
    "gap_tolerance_mm",
    "pairs",
    "touching_at_start",
    "touching_parts",
    "budget_s",
    "budget_exceeded",
    "budget_ran_out",
    "applied"
  ],
  "title": "SweepResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
joint: id|name; from, to: its value the sweep runs between (degrees for angles, mm for distances, or expressions); index? (which value, default 0); step? (between samples, in the joint's unit; default: fine enough that no part passes through another between two); refine?: mm (the first contact is bisected until no part moves more than this between the last clear value and the touching one; default 0.01); occurrences?: [ids or names] (checked against each other; default every occurrence), with against?: [ids or names] (the parts that stay: each of `occurrences` only against these), or contact_sets?: true (the pairs of the design's contact sets); exclude_pairs?: [[a, b]] (occurrences by id or name: pairs of bodies under a and b are not checked, such as a pin in its hole); budget_s?: seconds (at most 86400; past them the sweep stops with what it found; its work is then not capped. Without it the work caps, 4096 samples, 64 bisection steps and 500 million triangle tests, stop it the same way); report_gaps?: bool (the nearest gap at every sample, default false); apply?: bool (leave the design where the sweep stopped; default false: the design is not changed) → stopped_at (the last value clear of contact, or where a loop or limit stopped it; null: it reached `to`), stopped_by: {a, b, at: [x,y,z] (where they touch, world), a_part, b_part: {component, path: [occurrence names], path_ids} (where each touching body sits)} | "loop" | "limit" | "budget" (stopped_at: the last value checked clear) | null, samples: [{value, min_gap_mm?, pair?, parts?}], min_gap? (report_gaps: {part: {mm, at_value, to}}, the nearest each part came to another), unit, gap_method ("mesh": distances between the tessellations), gap_tolerance_mm (how far those can be off: 0 when every face is flat), pairs (checked), touching_at_start: [[a, b]] (pairs already touching at `from`, such as parts joined face to face or a door on its frame: these stop it only once they pass into each other deeper than they start), touching_parts (where their bodies sit), budget_s, budget_exceeded, budget_ran_out: "time" | "samples" | "bisections" (a contact reported less refined than `refine`) | "intersections" | "work" | null, applied. The parts are tested at the samples and through the bisection; the motion is on a copy (closed loops follow, contact sets do not stop it)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "joint.sweep",
  "label": "Sweep Joint",
  "panel": "",
  "params": "joint: id|name; from, to: its value the sweep runs between (degrees for angles, mm for distances, or expressions); index? (which value, default 0); step? (between samples, in the joint's unit; default: fine enough that no part passes through another between two); refine?: mm (the first contact is bisected until no part moves more than this between the last clear value and the touching one; default 0.01); occurrences?: [ids or names] (checked against each other; default every occurrence), with against?: [ids or names] (the parts that stay: each of `occurrences` only against these), or contact_sets?: true (the pairs of the design's contact sets); exclude_pairs?: [[a, b]] (occurrences by id or name: pairs of bodies under a and b are not checked, such as a pin in its hole); budget_s?: seconds (at most 86400; past them the sweep stops with what it found; its work is then not capped. Without it the work caps, 4096 samples, 64 bisection steps and 500 million triangle tests, stop it the same way); report_gaps?: bool (the nearest gap at every sample, default false); apply?: bool (leave the design where the sweep stopped; default false: the design is not changed) → stopped_at (the last value clear of contact, or where a loop or limit stopped it; null: it reached `to`), stopped_by: {a, b, at: [x,y,z] (where they touch, world), a_part, b_part: {component, path: [occurrence names], path_ids} (where each touching body sits)} | \"loop\" | \"limit\" | \"budget\" (stopped_at: the last value checked clear) | null, samples: [{value, min_gap_mm?, pair?, parts?}], min_gap? (report_gaps: {part: {mm, at_value, to}}, the nearest each part came to another), unit, gap_method (\"mesh\": distances between the tessellations), gap_tolerance_mm (how far those can be off: 0 when every face is flat), pairs (checked), touching_at_start: [[a, b]] (pairs already touching at `from`, such as parts joined face to face or a door on its frame: these stop it only once they pass into each other deeper than they start), touching_parts (where their bodies sit), budget_s, budget_exceeded, budget_ran_out: \"time\" | \"samples\" | \"bisections\" (a contact reported less refined than `refine`) | \"intersections\" | \"work\" | null, applied. The parts are tested at the samples and through the bisection; the motion is on a copy (closed loops follow, contact sets do not stop it)",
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
| [0.61.0](../../0.61.0/commands/joint.sweep.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/joint.sweep.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/joint.sweep.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.sweep.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/joint.sweep.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/joint.sweep.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/joint.sweep.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/joint.sweep.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/joint.sweep.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/joint.sweep.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/joint.sweep.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
