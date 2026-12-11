{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "inspect.interference",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/inspect.interference.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/inspect.interference.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/inspect.interference.json)

## Input JSON Schema

Find the pairs of solid bodies that share volume, in world placement, and how much. Pairs are ruled out by their boxes, then by their meshes; the pairs left are intersected exactly, slowest first, within \`budget\_s\`. Mesh bodies aren't intersected: each is listed in \`unchecked\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` against ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | Only pairs with one body in \`bodies\` and the other here, as in \`inspect.clearance\`. A name that is no body is refused. Default (or \`null\`): every pair of \`bodies\`. |  |
| ` bodies ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The bodies to check, by name. Default (or \`null\`): every body (but those in \`against\`, when it is given). A name that is no body is refused. |  |
| ` budget_s ` | ` number \| null ` | No | The seconds the exact checks may take, above 0, at most 86400 (a day). Pairs not finished by then are listed in \`unchecked\`, and the call returns. Default (or \`null\`): 240. | default: ` null `; maximum: ` 86400.0 `; exclusiveMinimum: ` 0 ` |
| ` envelopes ` | ` boolean \| null ` | No | Component envelopes (\`solid.bounding\_solid\` with \`component\`) are left out unless named (the default, false); true checks each one instead of the bodies inside it, and a body named inside one means it. An envelope is never paired with a body inside it. | default: ` null ` |
| ` exclude_pairs ` | ` array \| null ` | No | Pairs left out, such as a pin in its hole: \`\[a, b\]\`, each side a body's world name or an occurrence's id or name, matching every body under it. Default: none. |  |
| ` ignore_thread_engagement ` | ` boolean \| null ` | No | True leaves out of \`interferences\` a threaded part in a tapped hole of its own thread (same designation, same axis, threads overlapping along it): the screw of the library and its tapped hole share the thread's volume by design. They stay listed in \`thread\_engagements\`. Default false: they are reported as any other pair. | default: ` null ` |
| ` skip_within ` | ` enum ` | No | Pairs not to check: of bodies of one occurrence (\`occurrence\`), or inside one placed component, its subcomponents included (\`component\`), as in \`inspect.clearance\`. Default (or \`null\`): every pair. | enum: ` ["occurrence", "component", null] ` |


### Structure: ` against `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` exclude_pairs `

- ` Array item ` — ` array ` of ([` PartRef `](#input-json-schema-type-partref)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` PartRef `](#input-json-schema-type-partref)

### Referenced types

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type PartRef

` number \| string `

An occurrence's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "NameList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names (at most 10000)."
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
  "description": "Find the pairs of solid bodies that share volume, in world placement, and how much. Pairs are\nruled out by their boxes, then by their meshes; the pairs left are intersected exactly,\nslowest first, within `budget_s`. Mesh bodies aren't intersected: each is listed in\n`unchecked`.",
  "properties": {
    "against": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Only pairs with one body in `bodies` and the other here, as in `inspect.clearance`. A\nname that is no body is refused. Default (or `null`): every pair of `bodies`."
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to check, by name. Default (or `null`): every body (but those in `against`,\nwhen it is given). A name that is no body is refused."
    },
    "budget_s": {
      "default": null,
      "description": "The seconds the exact checks may take, above 0, at most 86400 (a day). Pairs not finished\nby then are listed in `unchecked`, and the call returns. Default (or `null`): 240.",
      "exclusiveMinimum": 0,
      "maximum": 86400.0,
      "type": [
        "number",
        "null"
      ]
    },
    "envelopes": {
      "default": null,
      "description": "Component envelopes (`solid.bounding_solid` with `component`) are left out unless named\n(the default, false); true checks each one instead of the bodies inside it, and a body\nnamed inside one means it. An envelope is never paired with a body inside it.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "exclude_pairs": {
      "description": "Pairs left out, such as a pin in its hole: `[a, b]`, each side a body's world name or an\noccurrence's id or name, matching every body under it. Default: none.",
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
    "ignore_thread_engagement": {
      "default": null,
      "description": "True leaves out of `interferences` a threaded part in a tapped hole of its own thread\n(same designation, same axis, threads overlapping along it): the screw of the library and\nits tapped hole share the thread's volume by design. They stay listed in\n`thread_engagements`. Default false: they are reported as any other pair.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "skip_within": {
      "description": "Pairs not to check: of bodies of one occurrence (`occurrence`), or inside one placed\ncomponent, its subcomponents included (`component`), as in `inspect.clearance`. Default\n(or `null`): every pair.",
      "enum": [
        "occurrence",
        "component",
        null
      ]
    }
  },
  "title": "InterferenceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.interference\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boolean_ms ` | ` number ` | Yes | The kernel's boolean and tessellation time, summed over the pairs, in ms. | format: ` "double" ` |
| ` budget_exceeded ` | ` boolean ` | Yes | Whether it ran out. |  |
| ` budget_s ` | ` number ` | Yes | The time budget, in seconds. | format: ` "double" ` |
| ` checked ` | ` integer ` | Yes | How many solid bodies were checked (with \`against\`: those of \`bodies\`). | minimum: ` 0 `; format: ` "uint" ` |
| ` count ` | ` integer ` | Yes | How many: 0 isn't "no overlap" while \`unchecked\` lists pairs. | minimum: ` 0 `; format: ` "uint" ` |
| ` interferences ` | ` array ` of ([` PlacedOverlap `](#output-json-schema-type-placedoverlap)) | Yes | The pairs that share volume, with the volume, its surface area, its box and its centre. |  |
| ` ms ` | ` number ` | Yes | The time the whole call took, in ms. | format: ` "double" ` |
| ` pairs_candidate ` | ` integer ` | Yes | The pairs whose boxes overlap. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_cleared ` | ` integer ` | Yes | Of those, the pairs cleared by their meshes, without a boolean. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_excluded ` | ` integer ` | Yes | The pairs left out by \`exclude\_pairs\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_intersected ` | ` integer ` | Yes | The pairs intersected exactly. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_not_checked ` | ` integer ` | Yes | The pairs not finished within the time budget. | minimum: ` 0 `; format: ` "uint" ` |
| ` skipped_pairs ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` slowest ` | ` array ` of ([` PairTime `](#output-json-schema-type-pairtime)) | Yes | The slowest pairs, at most 8, slowest first. |  |
| ` tessellate_ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` threads ` | ` integer ` | Yes | The worker threads the exact checks ran on; 0: on the calling thread. | minimum: ` 0 `; format: ` "uint" ` |
| ` truncated ` | ` boolean ` | Yes | Whether more than 20000 pairs had overlapping boxes, so \`skipped\_pairs\` were left out. |  |
| ` unchecked ` | ` array ` of ([` PlacedUnchecked `](#output-json-schema-type-placedunchecked)) | Yes | The pairs that couldn't be checked, with the reason (a boolean that failed, or the time budget ran out), and each mesh body (\`b\` is then \`null\`). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` thread_engagements ` | ` array ` of ([` ThreadEngagement `](#output-json-schema-type-threadengagement)) | No | The pairs of \`interferences\` that are a threaded part in a tapped hole of its own thread. Absent when there are none; left out of \`interferences\` and \`count\` with \`ignore\_thread\_engagement\`. |  |


### Structure: ` interferences `

- ` Array item ` — [` PlacedOverlap `](#output-json-schema-type-placedoverlap)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` slowest `

- ` Array item ` — [` PairTime `](#output-json-schema-type-pairtime)

### Structure: ` thread_engagements `

- ` Array item ` — [` ThreadEngagement `](#output-json-schema-type-threadengagement)

### Structure: ` unchecked `

- ` Array item ` — [` PlacedUnchecked `](#output-json-schema-type-placedunchecked)

### Referenced types

#### Output JSON Schema type OverlapBounds

` object `

A box, by its corners.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PairTime

` object `

The time one pair's exact check took, in ms.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` boolean_ms ` | ` number ` | Yes | The kernel's boolean time within it. | format: ` "double" ` |
| ` ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` tessellate_ms ` | ` number ` | Yes | The kernel's tessellation time within it. | format: ` "double" ` |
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


#### Output JSON Schema type PlacedOverlap

` object `

A pair that shares volume, and where each body sits in the assembly.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` a_part ` | [` PartPlace `](#output-json-schema-type-partplace) | Yes |  |  |
| ` area_mm2 ` | ` number ` | Yes | The area of the shared volume's surface (mm²). | format: ` "double" ` |
| ` b ` | ` string ` | Yes |  |  |
| ` b_part ` | [` PartPlace `](#output-json-schema-type-partplace) | Yes |  |  |
| ` bbox ` | [` OverlapBounds `](#output-json-schema-type-overlapbounds) | Yes |  |  |
| ` center ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` volume_mm3 ` | ` number ` | Yes | The volume they share (mm³). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PlacedUnchecked

` object `

A pair or mesh body not checked, and where each body sits in the assembly.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` a_part ` | [` PartPlace `](#output-json-schema-type-partplace) | Yes |  |  |
| ` b ` | ` string \| null ` | Yes | The other body; \`null\` for a mesh body. |  |
| ` b_part ` | [` PartPlace `](#output-json-schema-type-partplace) \| ` null ` | Yes | \`null\` for a mesh body. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` distance_mm ` | ` number \| null ` | No | Non-boolean minimum distance between the pair (mm), when overlap could not be worked out but the boundary distance was still computable; absent for mesh bodies or when distance could not be computed. | format: ` "double" ` |
| ` exact ` | ` boolean \| null ` | No | \`false\` when \`distance\_mm\` was measured on the meshes; absent when measured on the exact faces and edges or when \`distance\_mm\` is absent. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ThreadEngagement

` object `

A threaded part in a tapped hole of its own thread: the same designation, on the same axis. Shared by \`inspect.clearance\` and \`inspect.interference\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The body with the external thread (the screw). |  |
| ` b ` | ` string ` | Yes | The body with the internal thread (the tapped hole). |  |
| ` designation ` | ` string ` | Yes | The thread's designation, as the screw records it (\`M6\`). |  |
| ` engagement_length_mm ` | ` number ` | Yes | How far the two threads overlap along their common axis (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "OverlapBounds": {
      "description": "A box, by its corners.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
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
        "min",
        "max"
      ],
      "type": "object"
    },
    "PairTime": {
      "description": "The time one pair's exact check took, in ms.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "boolean_ms": {
          "description": "The kernel's boolean time within it.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "ms": {
          "format": "double",
          "type": "number"
        },
        "tessellate_ms": {
          "description": "The kernel's tessellation time within it.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "ms",
        "boolean_ms",
        "tessellate_ms"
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
    "PlacedOverlap": {
      "description": "A pair that shares volume, and where each body sits in the assembly.",
      "properties": {
        "a": {
          "type": "string"
        },
        "a_part": {
          "$ref": "#/$defs/PartPlace"
        },
        "area_mm2": {
          "description": "The area of the shared volume's surface (mm²).",
          "format": "double",
          "type": "number"
        },
        "b": {
          "type": "string"
        },
        "b_part": {
          "$ref": "#/$defs/PartPlace"
        },
        "bbox": {
          "$ref": "#/$defs/OverlapBounds"
        },
        "center": {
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
        "volume_mm3": {
          "description": "The volume they share (mm³).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "volume_mm3",
        "area_mm2",
        "bbox",
        "center",
        "a_part",
        "b_part"
      ],
      "type": "object"
    },
    "PlacedUnchecked": {
      "description": "A pair or mesh body not checked, and where each body sits in the assembly.",
      "properties": {
        "a": {
          "type": "string"
        },
        "a_part": {
          "$ref": "#/$defs/PartPlace"
        },
        "b": {
          "description": "The other body; `null` for a mesh body.",
          "type": [
            "string",
            "null"
          ]
        },
        "b_part": {
          "anyOf": [
            {
              "$ref": "#/$defs/PartPlace"
            },
            {
              "type": "null"
            }
          ],
          "description": "`null` for a mesh body."
        },
        "distance_mm": {
          "description": "Non-boolean minimum distance between the pair (mm), when overlap could not be worked out\nbut the boundary distance was still computable; absent for mesh bodies or when distance\ncould not be computed.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "exact": {
          "description": "`false` when `distance_mm` was measured on the meshes; absent when measured on the exact\nfaces and edges or when `distance_mm` is absent.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "reason",
        "a_part",
        "b_part"
      ],
      "type": "object"
    },
    "ThreadEngagement": {
      "description": "A threaded part in a tapped hole of its own thread: the same designation, on the same axis.\nShared by `inspect.clearance` and `inspect.interference`.",
      "properties": {
        "a": {
          "description": "The body with the external thread (the screw).",
          "type": "string"
        },
        "b": {
          "description": "The body with the internal thread (the tapped hole).",
          "type": "string"
        },
        "designation": {
          "description": "The thread's designation, as the screw records it (`M6`).",
          "type": "string"
        },
        "engagement_length_mm": {
          "description": "How far the two threads overlap along their common axis (mm).",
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
        "designation",
        "engagement_length_mm"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.interference` returns.",
  "properties": {
    "boolean_ms": {
      "description": "The kernel's boolean and tessellation time, summed over the pairs, in ms.",
      "format": "double",
      "type": "number"
    },
    "budget_exceeded": {
      "description": "Whether it ran out.",
      "type": "boolean"
    },
    "budget_s": {
      "description": "The time budget, in seconds.",
      "format": "double",
      "type": "number"
    },
    "checked": {
      "description": "How many solid bodies were checked (with `against`: those of `bodies`).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "count": {
      "description": "How many: 0 isn't \"no overlap\" while `unchecked` lists pairs.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "interferences": {
      "description": "The pairs that share volume, with the volume, its surface area, its box and its centre.",
      "items": {
        "$ref": "#/$defs/PlacedOverlap"
      },
      "type": "array"
    },
    "ms": {
      "description": "The time the whole call took, in ms.",
      "format": "double",
      "type": "number"
    },
    "pairs_candidate": {
      "description": "The pairs whose boxes overlap.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_cleared": {
      "description": "Of those, the pairs cleared by their meshes, without a boolean.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_excluded": {
      "description": "The pairs left out by `exclude_pairs`.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_intersected": {
      "description": "The pairs intersected exactly.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_not_checked": {
      "description": "The pairs not finished within the time budget.",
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
    "skipped_pairs": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "slowest": {
      "description": "The slowest pairs, at most 8, slowest first.",
      "items": {
        "$ref": "#/$defs/PairTime"
      },
      "type": "array"
    },
    "tessellate_ms": {
      "format": "double",
      "type": "number"
    },
    "thread_engagements": {
      "description": "The pairs of `interferences` that are a threaded part in a tapped hole of its own thread.\nAbsent when there are none; left out of `interferences` and `count` with\n`ignore_thread_engagement`.",
      "items": {
        "$ref": "#/$defs/ThreadEngagement"
      },
      "type": "array"
    },
    "threads": {
      "description": "The worker threads the exact checks ran on; 0: on the calling thread.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "truncated": {
      "description": "Whether more than 20000 pairs had overlapping boxes, so `skipped_pairs` were left out.",
      "type": "boolean"
    },
    "unchecked": {
      "description": "The pairs that couldn't be checked, with the reason (a boolean that failed, or the time\nbudget ran out), and each mesh body (`b` is then `null`).",
      "items": {
        "$ref": "#/$defs/PlacedUnchecked"
      },
      "type": "array"
    }
  },
  "required": [
    "interferences",
    "count",
    "checked",
    "unchecked",
    "truncated",
    "skipped_pairs",
    "pairs_candidate",
    "pairs_cleared",
    "pairs_intersected",
    "pairs_not_checked",
    "pairs_excluded",
    "budget_s",
    "budget_exceeded",
    "threads",
    "boolean_ms",
    "tessellate_ms",
    "slowest",
    "ms"
  ],
  "title": "InterferenceResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names] (default: all, in world placement, but those in `against`; a name that is no body is refused); against?: [names] (only pairs with one body in `bodies` and the other here; a body named in both pairs with either, never with itself; a name that is no body is refused); skip_within?: "occurrence" (pairs of bodies of one occurrence) | "component" (pairs of bodies inside one placed component, its subcomponents included) | null (every pair, as in inspect.clearance); budget_s?: seconds (default 240, at most 86400: pairs not finished by then are listed in unchecked as "not checked: the time budget … ran out" and the call returns); exclude_pairs?: [[a, b]] (pairs left out, such as a pin in its hole: each side a body's world name or an occurrence id|name, matching every body under it; pairs_excluded counts them); envelopes?: bool (default false: component envelopes, solid.bounding_solid with `component`, are left out unless named; true: each is checked instead of the bodies inside it, and a body named inside one means it; an envelope and a body inside it are never paired, counted in pairs_excluded); ignore_thread_engagement?: bool (default false: a threaded part of the library seated in a tapped hole of its own thread, same size and pitch on the same axis, is listed in thread_engagements: [{a: the screw, b: the tapped body, designation, engagement_length_mm}] and also stays in interferences; true: it is left out of interferences and count) → interferences: pairs that overlap with the overlap volume, area, bounding box and centre, and a_part, b_part: {component, path: [occurrence names], path_ids} where each body sits (also on unchecked pairs); unchecked: [{a, b, reason}], the pairs that could not be checked, with the reason, and each mesh body (STL, 3MF or OBJ import: not intersected) as {a: name, b: null, reason: "mesh body: not checked"}, and each pair with an open body (surface body or open shell) that touches or lies inside the other with reason "open body: not checked ...", so count: 0 is not read as no overlap (checked counts the solid bodies; with against, those of bodies). Bodies are pruned by bounding box first, then by their display meshes (pairs whose meshes stay apart by more than their chord tolerances, neither inside the other, are clear without a boolean), so any number of bodies is fine; the pairs left are intersected exactly, in parallel on desktop, the slowest first; at most 20000 pairs whose boxes overlap are intersected per call (truncated: true and skipped_pairs: n say when more were left out). Also: pairs_candidate (the pairs in scope, by bodies, against and skip_within, whose boxes overlap), pairs_cleared (by the meshes), pairs_intersected, pairs_not_checked, pairs_excluded, budget_exceeded, threads (worker threads; 0: on the calling thread), boolean_ms and tessellate_ms (kernel time summed over the pairs), slowest: [{a, b, ms, boolean_ms, tessellate_ms}] and ms
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "inspect.interference",
  "label": "Interference",
  "panel": "INSPECT",
  "params": "bodies?: [names] (default: all, in world placement, but those in `against`; a name that is no body is refused); against?: [names] (only pairs with one body in `bodies` and the other here; a body named in both pairs with either, never with itself; a name that is no body is refused); skip_within?: \"occurrence\" (pairs of bodies of one occurrence) | \"component\" (pairs of bodies inside one placed component, its subcomponents included) | null (every pair, as in inspect.clearance); budget_s?: seconds (default 240, at most 86400: pairs not finished by then are listed in unchecked as \"not checked: the time budget … ran out\" and the call returns); exclude_pairs?: [[a, b]] (pairs left out, such as a pin in its hole: each side a body's world name or an occurrence id|name, matching every body under it; pairs_excluded counts them); envelopes?: bool (default false: component envelopes, solid.bounding_solid with `component`, are left out unless named; true: each is checked instead of the bodies inside it, and a body named inside one means it; an envelope and a body inside it are never paired, counted in pairs_excluded); ignore_thread_engagement?: bool (default false: a threaded part of the library seated in a tapped hole of its own thread, same size and pitch on the same axis, is listed in thread_engagements: [{a: the screw, b: the tapped body, designation, engagement_length_mm}] and also stays in interferences; true: it is left out of interferences and count) → interferences: pairs that overlap with the overlap volume, area, bounding box and centre, and a_part, b_part: {component, path: [occurrence names], path_ids} where each body sits (also on unchecked pairs); unchecked: [{a, b, reason}], the pairs that could not be checked, with the reason, and each mesh body (STL, 3MF or OBJ import: not intersected) as {a: name, b: null, reason: \"mesh body: not checked\"}, and each pair with an open body (surface body or open shell) that touches or lies inside the other with reason \"open body: not checked ...\", so count: 0 is not read as no overlap (checked counts the solid bodies; with against, those of bodies). Bodies are pruned by bounding box first, then by their display meshes (pairs whose meshes stay apart by more than their chord tolerances, neither inside the other, are clear without a boolean), so any number of bodies is fine; the pairs left are intersected exactly, in parallel on desktop, the slowest first; at most 20000 pairs whose boxes overlap are intersected per call (truncated: true and skipped_pairs: n say when more were left out). Also: pairs_candidate (the pairs in scope, by bodies, against and skip_within, whose boxes overlap), pairs_cleared (by the meshes), pairs_intersected, pairs_not_checked, pairs_excluded, budget_exceeded, threads (worker threads; 0: on the calling thread), boolean_ms and tessellate_ms (kernel time summed over the pairs), slowest: [{a, b, ms, boolean_ms, tessellate_ms}] and ms",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/inspect.interference.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.interference.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.interference.md) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/inspect.interference.md) | metadata changed | input: modified, output: modified |
| [0.52.0](../../0.52.0/commands/inspect.interference.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.interference.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/inspect.interference.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.interference.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.interference.md) | metadata changed | input: modified |
| [0.43.0](../../0.43.0/commands/inspect.interference.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.interference.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
