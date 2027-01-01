{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint.find_limits",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/joint.find_limits.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/joint.find_limits.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/joint.find_limits.json)

## Input JSON Schema

Find where each value of a joint can go before the parts it moves touch another body. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | [` JointRef `](#input-json-schema-type-jointref) | Yes |  |  |
| ` against ` | [` Against `](#input-json-schema-type-against) \| ` null ` | No | Check the selected occurrences against these parts, or "\*" for the rest of the design. |  |
| ` contact_sets ` | ` boolean \| null ` | No | Check the pairs of the design's contact sets instead (not with \`occurrences\`). | default: ` null ` |
| ` exclude_pairs ` | ` array \| null ` | No | Pairs left out: \`\[a, b\]\`, each an occurrence id or name (all bodies under it) or a placed body name. Occurrence names take precedence. Default: none. |  |
| ` index ` | ` integer \| null ` | No | Which value (0 for a revolute's angle). Default: every value of the joint. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrences ` | ` array ` of ([` PartRef `](#input-json-schema-type-partref)) | No | The parts checked against each other. Default: every occurrence. |  |
| ` refine ` | ` number \| null ` | No | mm: each stop is bisected until no part moves more than this between the last clear value and the touching one (above 0, at most 1000). Default: 0.01. | default: ` null `; format: ` "double" ` |
| ` step ` | ` number \| null ` | No | Between samples, in the value's unit (degrees for angles, mm for distances; above 0). Default: fine enough that no part passes through another between two. | default: ` null `; format: ` "double" ` |


### Structure: ` against `

- ` anyOf 1 ` — [` Against `](#input-json-schema-type-against)
- ` anyOf 2 ` — ` null `

### Structure: ` exclude_pairs `

- ` Array item ` — ` array ` of ([` ExcludeRef `](#input-json-schema-type-excluderef)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` ExcludeRef `](#input-json-schema-type-excluderef)

### Structure: ` occurrences `

- ` Array item ` — [` PartRef `](#input-json-schema-type-partref)

### Referenced types

#### Input JSON Schema type Against

[` PartList `](#input-json-schema-type-partlist) \| ` string `



- ` anyOf 1 ` — [` PartList `](#input-json-schema-type-partlist)
- ` anyOf 2 ` — ` string `: enum: ` ["*"] `

#### Input JSON Schema type ExcludeRef

` number \| string `

An occurrence id or name, or a placed body name.


#### Input JSON Schema type JointRef

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type PartList

` array ` of (` number \| string `)

Occurrences by id or name, or 0 or root for the top-level bodies. maxItems: ` 10000 `

- ` Array item ` — ` number \| string `

#### Input JSON Schema type PartRef

` number \| string `

An occurrence's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Against": {
      "anyOf": [
        {
          "$ref": "#/$defs/PartList"
        },
        {
          "enum": [
            "*"
          ],
          "type": "string"
        }
      ]
    },
    "ExcludeRef": {
      "description": "An occurrence id or name, or a placed body name.",
      "type": [
        "number",
        "string"
      ]
    },
    "JointRef": {
      "description": "A joint's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "PartList": {
      "description": "Occurrences by id or name, or 0 or root for the top-level bodies.",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 10000,
      "type": "array"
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
  "description": "Find where each value of a joint can go before the parts it moves touch another body. The\ndesign is not changed.",
  "properties": {
    "against": {
      "anyOf": [
        {
          "$ref": "#/$defs/Against"
        },
        {
          "type": "null"
        }
      ],
      "description": "Check the selected occurrences against these parts, or \"*\" for the rest of the design."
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
      "description": "Pairs left out: `[a, b]`, each an occurrence id or name (all bodies under it)\nor a placed body name. Occurrence names take precedence. Default: none.",
      "items": {
        "items": {
          "$ref": "#/$defs/ExcludeRef"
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
    "index": {
      "default": null,
      "description": "Which value (0 for a revolute's angle). Default: every value of the joint.",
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
      "description": "mm: each stop is bisected until no part moves more than this between the last clear value\nand the touching one (above 0, at most 1000). Default: 0.01.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "step": {
      "default": null,
      "description": "Between samples, in the value's unit (degrees for angles, mm for distances; above 0).\nDefault: fine enough that no part passes through another between two.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "joint"
  ],
  "title": "FindLimitsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.find\_limits\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` gap_method ` | ` string ` | Yes | \`brep\`: solid gaps. \`mesh\`: at least one pair used contact triangles. |  |
| ` gap_tolerance_mm ` | ` number ` | Yes | Largest gap error allowance over the searches in both directions, in millimetres. | format: ` "double" ` |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` overlapping_at_start ` | ` array ` of ([` Overlap `](#output-json-schema-type-overlap)) | Yes | Pairs of those already passing into each other, deeper than a touch. |  |
| ` pairs ` | ` integer ` | Yes | How many pairs of parts are checked. | minimum: ` 0 `; format: ` "uint" ` |
| ` refine_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` touching_at_start ` | ` array ` of (` array ` of (` string `)) | Yes | Pairs of parts touching where the search starts: they stop it only once they pass into each other deeper than they start. |  |
| ` values ` | ` array ` of ([` FoundLimits `](#output-json-schema-type-foundlimits)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` intended ` | ` array ` of ([` DeclaredPair `](#output-json-schema-type-declaredpair)) | No | Pairs of bodies declared intended, for the session (\`inspect.interference\`'s \`exclude\_pairs\` with a reason) or saved in the design (\`assembly.intended\_contact.add\`): not checked, so they never stop the search. Absent when none. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` intended `

- ` Array item ` — [` DeclaredPair `](#output-json-schema-type-declaredpair)

### Structure: ` overlapping_at_start `

- ` Array item ` — [` Overlap `](#output-json-schema-type-overlap)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` touching_at_start `

- ` Array item ` — ` array ` of (` string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` string `

### Structure: ` values `

- ` Array item ` — [` FoundLimits `](#output-json-schema-type-foundlimits)

### Referenced types

#### Output JSON Schema type DeclaredPair

` object `

A pair of bodies declared intended (#32248): left out of a check, with why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes | Why the two are meant to meet, as declared. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FoundLimits

` object `

One value's limits.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` string ` | Yes | Its name (angle, distance, …). |  |
| ` index ` | ` integer ` | Yes | Which value of the joint. | minimum: ` 0 `; format: ` "uint" ` |
| ` max ` | ` number \| null ` | Yes | The highest value clear of contact, or \`null\` (\`max\_by\` is \`range\`). | format: ` "double" ` |
| ` max_by ` | [` Stop `](#output-json-schema-type-stop) | Yes |  |  |
| ` min ` | ` number \| null ` | Yes | The lowest value clear of contact, or \`null\` (\`min\_by\` is \`range\`). | format: ` "double" ` |
| ` min_by ` | [` Stop `](#output-json-schema-type-stop) | Yes |  |  |
| ` range ` | ` number ` | Yes | How far each way the search went: a turn (360) for an angle, the parts' reach for a distance. | format: ` "double" ` |
| ` unit ` | ` string ` | Yes | \`deg\` or \`mm\`. |  |
| ` value ` | ` number ` | Yes | Where it is now, which the search starts from. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Overlap

` object `

Two parts already passing into each other where the search starts.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` depth_mm ` | ` number ` | Yes | How deep (mm): the certified lower bound, 0 for a part with no depth bound (such as an offset face) that shares volume with the other. | format: ` "double" ` |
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

#### Output JSON Schema type Why

` string `

Why a side stopped short of contact. enum: ` ["loop", "limit", "turn", "range", "budget"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DeclaredPair": {
      "description": "A pair of bodies declared intended (#32248): left out of a check, with why.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why the two are meant to meet, as declared.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "reason"
      ],
      "type": "object"
    },
    "FoundLimits": {
      "description": "One value's limits.",
      "properties": {
        "dof": {
          "description": "Its name (angle, distance, …).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "Which value of the joint.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "max": {
          "description": "The highest value clear of contact, or `null` (`max_by` is `range`).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "max_by": {
          "$ref": "#/$defs/Stop"
        },
        "min": {
          "description": "The lowest value clear of contact, or `null` (`min_by` is `range`).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "min_by": {
          "$ref": "#/$defs/Stop"
        },
        "range": {
          "description": "How far each way the search went: a turn (360) for an angle, the parts' reach for a\ndistance.",
          "format": "double",
          "type": "number"
        },
        "unit": {
          "description": "`deg` or `mm`.",
          "type": "string"
        },
        "value": {
          "description": "Where it is now, which the search starts from.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "index",
        "dof",
        "unit",
        "value",
        "min",
        "max",
        "min_by",
        "max_by",
        "range"
      ],
      "type": "object"
    },
    "Overlap": {
      "description": "Two parts already passing into each other where the search starts.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "depth_mm": {
          "description": "How deep (mm): the certified lower bound, 0 for a part with no depth bound (such as an\noffset face) that shares volume with the other.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "depth_mm"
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
  "description": "What `joint.find_limits` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "gap_method": {
      "description": "`brep`: solid gaps. `mesh`: at least one pair used contact triangles.",
      "type": "string"
    },
    "gap_tolerance_mm": {
      "description": "Largest gap error allowance over the searches in both directions, in millimetres.",
      "format": "double",
      "type": "number"
    },
    "intended": {
      "description": "Pairs of bodies declared intended, for the session (`inspect.interference`'s\n`exclude_pairs` with a reason) or saved in the design (`assembly.intended_contact.add`):\nnot checked, so they never stop the search. Absent when none.",
      "items": {
        "$ref": "#/$defs/DeclaredPair"
      },
      "type": "array"
    },
    "joint": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "type": "string"
    },
    "overlapping_at_start": {
      "description": "Pairs of those already passing into each other, deeper than a touch.",
      "items": {
        "$ref": "#/$defs/Overlap"
      },
      "type": "array"
    },
    "pairs": {
      "description": "How many pairs of parts are checked.",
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
    "touching_at_start": {
      "description": "Pairs of parts touching where the search starts: they stop it only once they pass into\neach other deeper than they start.",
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
    "values": {
      "items": {
        "$ref": "#/$defs/FoundLimits"
      },
      "type": "array"
    }
  },
  "required": [
    "joint",
    "name",
    "values",
    "refine_mm",
    "gap_method",
    "gap_tolerance_mm",
    "pairs",
    "touching_at_start",
    "overlapping_at_start"
  ],
  "title": "FindLimitsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
joint: id|name; index? (one value; default every value); refine?, step?, occurrences?, against?, contact_sets?, exclude_pairs? (as joint.sweep) → values: [{index, dof, unit, value (now), min, max, min_by, max_by, range}], each value swept both ways from where it is (a value a motion link sets is left out, and refused when it is the only one asked for), its own limits ignored, closed loops following; each side stops at the first contact (bisected to `refine`), where a loop cannot close, or at another limit (another value's, or another joint's through a motion link): min_by/max_by {a, b, at} | "loop" | "limit" | "budget" (its work ran out: the last value checked clear) | "turn" (an angle with no contact within a turn: a turn from the other side, or ±180° from now when nothing is met at all) | "range" (a distance with no contact within the parts' reach: min/max null); touching_at_start, overlapping_at_start: [{a, b, depth_mm}] (already passing into each other: they stop it only going deeper; depth_mm is the certified lower bound, 0 for a part with no depth bound, such as an offset face, that is not stopped by sharing more volume), intended?: [{a, b, reason}] (pairs declared intended, as joint.sweep: not checked), refine_mm, gap_method, gap_tolerance_mm, pairs (0: no two parts to check, so nothing is swept). The design is not changed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "joint.find_limits",
  "label": "Find Joint Limits",
  "panel": "",
  "params": "joint: id|name; index? (one value; default every value); refine?, step?, occurrences?, against?, contact_sets?, exclude_pairs? (as joint.sweep) → values: [{index, dof, unit, value (now), min, max, min_by, max_by, range}], each value swept both ways from where it is (a value a motion link sets is left out, and refused when it is the only one asked for), its own limits ignored, closed loops following; each side stops at the first contact (bisected to `refine`), where a loop cannot close, or at another limit (another value's, or another joint's through a motion link): min_by/max_by {a, b, at} | \"loop\" | \"limit\" | \"budget\" (its work ran out: the last value checked clear) | \"turn\" (an angle with no contact within a turn: a turn from the other side, or ±180° from now when nothing is met at all) | \"range\" (a distance with no contact within the parts' reach: min/max null); touching_at_start, overlapping_at_start: [{a, b, depth_mm}] (already passing into each other: they stop it only going deeper; depth_mm is the certified lower bound, 0 for a part with no depth bound, such as an offset face, that is not stopped by sharing more volume), intended?: [{a, b, reason}] (pairs declared intended, as joint.sweep: not checked), refine_mm, gap_method, gap_tolerance_mm, pairs (0: no two parts to check, so nothing is swept). The design is not changed",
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
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
