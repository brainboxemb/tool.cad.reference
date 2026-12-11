{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "inspect.free_occurrences",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/inspect.free_occurrences.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/inspect.free_occurrences.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/inspect.free_occurrences.json)

## Input JSON Schema

List the top-level occurrences that are not grounded and have degrees of freedom left (or no joint at all), from the joint solve, with each one's nearest neighbour measured on the exact bodies, and the library fasteners (standard parts) with no joint to the part they touch.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | ` array \| null ` | No | Only these occurrences, each an id or a name (default or \`null\`: every top-level occurrence). A name that is no occurrence is refused. |  |


### Structure: ` occurrences `

- ` Array item ` — [` PartRef `](#input-json-schema-type-partref)

### Referenced types

#### Input JSON Schema type PartRef

` number \| string `

An occurrence's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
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
  "description": "List the top-level occurrences that are not grounded and have degrees of freedom left (or no\njoint at all), from the joint solve, with each one's nearest neighbour measured on the exact\nbodies, and the library fasteners (standard parts) with no joint to the part they touch.",
  "properties": {
    "occurrences": {
      "description": "Only these occurrences, each an id or a name (default or `null`: every top-level\noccurrence). A name that is no occurrence is refused.",
      "items": {
        "$ref": "#/$defs/PartRef"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "FreeOccurrencesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.free\_occurrences\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | ` array ` of ([` FreeOccurrence `](#output-json-schema-type-freeoccurrence)) | Yes |  |  |
| ` summary ` | [` FreeOccurrencesSummary `](#output-json-schema-type-freeoccurrencessummary) | Yes |  |  |
| ` unchecked_count ` | ` integer ` | Yes | Mesh bodies (not measured) plus pairs the distance check could not measure: non-zero means some \`nearest\_neighbor\` may be missing or farther than the truth. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` occurrences `

- ` Array item ` — [` FreeOccurrence `](#output-json-schema-type-freeoccurrence)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FreeOccurrence

` object `

One free occurrence.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | The degrees of freedom the joints leave it (6: free). | minimum: ` 0 `; format: ` "uint" ` |
| ` is_fastener ` | ` boolean ` | Yes | Whether it is a standard part from the library (a fastener, washer, nut, pin). |  |
| ` joints ` | ` integer ` | Yes | How many joints (not suppressed) join it. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` nearest_neighbor ` | [` NearestNeighbor `](#output-json-schema-type-nearestneighbor) \| ` null ` | Yes | The nearest other occurrence; \`null\` when it has no body or none could be measured. |  |
| ` occurrence ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` unseated_fastener ` | ` boolean ` | Yes | A fastener with no joint to a part it touches or to the part it is nearest to (or with no joint at all, when it has no neighbour). With nothing grounded the solver fixes the first joint's A side (dof 0), which is then not listed, as in \`joint.list\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FreeOccurrencesSummary

` object `

The count of each finding.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` free ` | ` integer ` | Yes | Occurrences listed. | minimum: ` 0 `; format: ` "uint" ` |
| ` unseated_fasteners ` | ` integer ` | Yes | Of those, the unseated fasteners. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NearestNeighbor

` object `

The nearest other occurrence, by the distance between the exact bodies.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance_mm ` | ` number ` | Yes | The distance between the two parts (mm); 0 when they touch or overlap. | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` occurrence ` | ` integer ` | Yes | The top-level occurrence it belongs to (0: a body of the design itself). | minimum: ` 0 `; format: ` "uint64" ` |
| ` touching ` | ` boolean ` | Yes | Whether the two parts touch or overlap (distance 0). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FreeOccurrence": {
      "description": "One free occurrence.",
      "properties": {
        "dof": {
          "description": "The degrees of freedom the joints leave it (6: free).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "is_fastener": {
          "description": "Whether it is a standard part from the library (a fastener, washer, nut, pin).",
          "type": "boolean"
        },
        "joints": {
          "description": "How many joints (not suppressed) join it.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "nearest_neighbor": {
          "anyOf": [
            {
              "$ref": "#/$defs/NearestNeighbor"
            },
            {
              "type": "null"
            }
          ],
          "description": "The nearest other occurrence; `null` when it has no body or none could be measured."
        },
        "occurrence": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "unseated_fastener": {
          "description": "A fastener with no joint to a part it touches or to the part it is nearest to (or with no\njoint at all, when it has no neighbour). With nothing grounded the solver fixes the first\njoint's A side (dof 0), which is then not listed, as in `joint.list`.",
          "type": "boolean"
        }
      },
      "required": [
        "occurrence",
        "name",
        "dof",
        "joints",
        "nearest_neighbor",
        "is_fastener",
        "unseated_fastener"
      ],
      "type": "object"
    },
    "FreeOccurrencesSummary": {
      "description": "The count of each finding.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "free": {
          "description": "Occurrences listed.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unseated_fasteners": {
          "description": "Of those, the unseated fasteners.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "free",
        "unseated_fasteners"
      ],
      "type": "object"
    },
    "NearestNeighbor": {
      "description": "The nearest other occurrence, by the distance between the exact bodies.",
      "properties": {
        "distance_mm": {
          "description": "The distance between the two parts (mm); 0 when they touch or overlap.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "occurrence": {
          "description": "The top-level occurrence it belongs to (0: a body of the design itself).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "touching": {
          "description": "Whether the two parts touch or overlap (distance 0).",
          "type": "boolean"
        }
      },
      "required": [
        "occurrence",
        "name",
        "distance_mm",
        "touching"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.free_occurrences` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "occurrences": {
      "items": {
        "$ref": "#/$defs/FreeOccurrence"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "summary": {
      "$ref": "#/$defs/FreeOccurrencesSummary"
    },
    "unchecked_count": {
      "description": "Mesh bodies (not measured) plus pairs the distance check could not measure: non-zero means\nsome `nearest_neighbor` may be missing or farther than the truth.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "occurrences",
    "summary",
    "unchecked_count"
  ],
  "title": "FreeOccurrencesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrences?: [id|name] (only these top-level occurrences; default: every one) → occurrences: [{occurrence, name, dof, joints (not suppressed, to other occurrences), nearest_neighbor: {occurrence (0: a body of the design itself), name, distance_mm, touching} | null, is_fastener (a standard part of parts.library other than a bearing), unseated_fastener (a fastener with no joint to a part it touches or to its nearest neighbour, or with no joint at all and no neighbour)}] (top-level occurrences that are not grounded and have dof > 0, which includes those with no joint; a group nothing fixed reaches holds one of its own parts (dof 0), which is then not listed, as in joint.list); summary: {free, unseated_fasteners}; unchecked_count (mesh bodies, which are not measured, plus pairs the distance check could not measure; 0 when nothing is free; non-zero means a neighbour may be missing). Degrees of freedom are those of joint.list; neighbours are the nearest bodies of inspect.clearance, measured on the exact faces and edges (reads only: nothing changes)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "inspect.free_occurrences",
  "label": "Free Occurrences",
  "panel": "",
  "params": "occurrences?: [id|name] (only these top-level occurrences; default: every one) → occurrences: [{occurrence, name, dof, joints (not suppressed, to other occurrences), nearest_neighbor: {occurrence (0: a body of the design itself), name, distance_mm, touching} | null, is_fastener (a standard part of parts.library other than a bearing), unseated_fastener (a fastener with no joint to a part it touches or to its nearest neighbour, or with no joint at all and no neighbour)}] (top-level occurrences that are not grounded and have dof > 0, which includes those with no joint; a group nothing fixed reaches holds one of its own parts (dof 0), which is then not listed, as in joint.list); summary: {free, unseated_fasteners}; unchecked_count (mesh bodies, which are not measured, plus pairs the distance check could not measure; 0 when nothing is free; non-zero means a neighbour may be missing). Degrees of freedom are those of joint.list; neighbours are the nearest bodies of inspect.clearance, measured on the exact faces and edges (reads only: nothing changes)",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/inspect.free_occurrences.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.free_occurrences.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.free_occurrences.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
