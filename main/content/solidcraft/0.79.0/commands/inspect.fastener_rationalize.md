{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.fastener_rationalize",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.fastener_rationalize.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.fastener_rationalize.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.fastener_rationalize.json)

## Input JSON Schema

\`inspect.fastener\_rationalize\`: the library fasteners of the assembly by SKU, and the rare ones that a longer screw of the common SKU can replace.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max_extension_mm ` | ` number \| null ` | No | The most the common SKU's length may exceed the rare one's, in mm (0 to 1000, default 5). | default: ` null `; minimum: ` 0.0 `; maximum: ` 1000.0 `; format: ` "double" ` |
| ` max_orphan_count ` | ` integer \| null ` | No | A SKU with this many fasteners or fewer is rare, a candidate to fold into another (a whole number from 0, default 2). | default: ` null `; minimum: ` 0 `; maximum: ` 100000 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`inspect.fastener_rationalize`: the library fasteners of the assembly by SKU, and the rare\nones that a longer screw of the common SKU can replace.",
  "properties": {
    "max_extension_mm": {
      "default": null,
      "description": "The most the common SKU's length may exceed the rare one's, in mm (0 to 1000, default 5).",
      "format": "double",
      "maximum": 1000.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    },
    "max_orphan_count": {
      "default": null,
      "description": "A SKU with this many fasteners or fewer is rare, a candidate to fold into another (a\nwhole number from 0, default 2).",
      "format": "uint64",
      "maximum": 100000,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "FastenerRationalizeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`inspect.fastener\_rationalize\`'s reply.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` consolidation_candidates ` | ` array ` of ([` Candidate `](#output-json-schema-type-candidate)) | Yes | The rare SKUs a common one can replace, one per rare SKU. |  |
| ` potential_sku_reduction ` | ` integer ` | Yes | How many SKUs would go if every candidate with \`safe\_verified\` true were taken. | minimum: ` 0 `; format: ` "uint" ` |
| ` skus ` | ` array ` of ([` Sku `](#output-json-schema-type-sku)) | Yes | Each SKU with its count, by family, size, length and thread. |  |
| ` total_fasteners ` | ` integer ` | Yes | How many library fasteners with a length (screws, bolts, set screws, pins) are placed. | minimum: ` 0 `; format: ` "uint" ` |
| ` unique_skus ` | ` integer ` | Yes | How many different SKUs they make. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` consolidation_candidates `

- ` Array item ` — [` Candidate `](#output-json-schema-type-candidate)

### Structure: ` skus `

- ` Array item ` — [` Sku `](#output-json-schema-type-sku)

### Referenced types

#### Output JSON Schema type Candidate

` object `

A rare SKU folded into a common one of the same family, size and thread, longer by a little.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` affected_occurrences ` | ` array ` of (` integer `) | Yes | The occurrences that would change, by id. |  |
| ` delta_length_mm ` | ` number ` | Yes | How much longer the common SKU is, in mm. | format: ` "double" ` |
| ` from_sku ` | ` string ` | Yes | The rare SKU, as \`family size x length\`. |  |
| ` reason ` | ` string ` | Yes | Why this one, and what was checked. |  |
| ` safe_verified ` | ` boolean ` | Yes | Every affected screw was found in a hole and the longer one fits it: it stops short of a blind hole's floor, or its extra length lies in free space. |  |
| ` to_sku ` | ` string ` | Yes | The common SKU that replaces it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Sku

` object `

One SKU: a family, size, length and thread.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many occurrences it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` family ` | ` string ` | Yes | The part family, as \`parts.library\` names it. |  |
| ` length ` | ` number ` | Yes | The length, in mm. | format: ` "double" ` |
| ` occurrences ` | ` array ` of (` integer `) | Yes | Their ids. |  |
| ` size ` | ` string ` | Yes | The size (\`M6\`). |  |
| ` thread ` | ` string ` | Yes | How the thread is made: \`cosmetic\` or \`modeled\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Candidate": {
      "description": "A rare SKU folded into a common one of the same family, size and thread, longer by a little.",
      "properties": {
        "affected_occurrences": {
          "description": "The occurrences that would change, by id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "delta_length_mm": {
          "description": "How much longer the common SKU is, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from_sku": {
          "description": "The rare SKU, as `family size x length`.",
          "type": "string"
        },
        "reason": {
          "description": "Why this one, and what was checked.",
          "type": "string"
        },
        "safe_verified": {
          "description": "Every affected screw was found in a hole and the longer one fits it: it stops short of a\nblind hole's floor, or its extra length lies in free space.",
          "type": "boolean"
        },
        "to_sku": {
          "description": "The common SKU that replaces it.",
          "type": "string"
        }
      },
      "required": [
        "from_sku",
        "to_sku",
        "affected_occurrences",
        "delta_length_mm",
        "reason",
        "safe_verified"
      ],
      "type": "object"
    },
    "Sku": {
      "description": "One SKU: a family, size, length and thread.",
      "properties": {
        "count": {
          "description": "How many occurrences it has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "family": {
          "description": "The part family, as `parts.library` names it.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "length": {
          "description": "The length, in mm.",
          "format": "double",
          "type": "number"
        },
        "occurrences": {
          "description": "Their ids.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "size": {
          "description": "The size (`M6`).",
          "type": "string"
        },
        "thread": {
          "description": "How the thread is made: `cosmetic` or `modeled`.",
          "type": "string"
        }
      },
      "required": [
        "family",
        "size",
        "length",
        "thread",
        "count",
        "occurrences"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "`inspect.fastener_rationalize`'s reply.",
  "properties": {
    "consolidation_candidates": {
      "description": "The rare SKUs a common one can replace, one per rare SKU.",
      "items": {
        "$ref": "#/$defs/Candidate"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "potential_sku_reduction": {
      "description": "How many SKUs would go if every candidate with `safe_verified` true were taken.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "skus": {
      "description": "Each SKU with its count, by family, size, length and thread.",
      "items": {
        "$ref": "#/$defs/Sku"
      },
      "type": "array"
    },
    "total_fasteners": {
      "description": "How many library fasteners with a length (screws, bolts, set screws, pins) are placed.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "unique_skus": {
      "description": "How many different SKUs they make.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "total_fasteners",
    "unique_skus",
    "skus",
    "consolidation_candidates",
    "potential_sku_reduction"
  ],
  "title": "FastenerRationalize",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
max_orphan_count?: whole number (default 2: a SKU with that many fasteners or fewer is rare); max_extension_mm?: mm (default 5: the most a common SKU's length may exceed a rare one's) → total_fasteners, unique_skus, skus: [{family, size, length, thread, count, occurrences: [ids]}], consolidation_candidates: [{from_sku, to_sku, affected_occurrences, delta_length_mm, reason, safe_verified}] (a rare SKU, folded into a SKU of the same family, size and thread with more than max_orphan_count fasteners and a length longer by up to max_extension_mm; safe_verified: every screw was found in a hole that takes the longer one, short of a blind floor (less two thread pitches in a tapped hole) or into free space; a blind floor in the way leaves the proposal out), potential_sku_reduction (candidates with safe_verified). Counts the placed library screws, bolts, set screws and pins (parts with a length)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.fastener_rationalize",
  "label": "Rationalize Fasteners",
  "panel": "",
  "params": "max_orphan_count?: whole number (default 2: a SKU with that many fasteners or fewer is rare); max_extension_mm?: mm (default 5: the most a common SKU's length may exceed a rare one's) → total_fasteners, unique_skus, skus: [{family, size, length, thread, count, occurrences: [ids]}], consolidation_candidates: [{from_sku, to_sku, affected_occurrences, delta_length_mm, reason, safe_verified}] (a rare SKU, folded into a SKU of the same family, size and thread with more than max_orphan_count fasteners and a length longer by up to max_extension_mm; safe_verified: every screw was found in a hole that takes the longer one, short of a blind floor (less two thread pitches in a tapped hole) or into free space; a blind floor in the way leaves the proposal out), potential_sku_reduction (candidates with safe_verified). Counts the placed library screws, bolts, set screws and pins (parts with a length)",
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
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
