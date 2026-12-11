{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "inspect.clearance",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/inspect.clearance.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/inspect.clearance.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/inspect.clearance.json)

## Input JSON Schema

Find the solid bodies that overlap, and those closer than \`clearance\`, in world placement. Distances are measured on the exact faces and edges; the meshes only rule pairs out. Mesh bodies aren't measured: each is listed in \`unchecked\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` against ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Only pairs with one body in \`bodies\` and the other here. |  |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to check (default: every solid body but those in \`against\`). |  |
| ` clearance ` | ` number \| null ` | No | Report pairs closer than this, in mm: 0 to 1 000 000 (default 0). | default: ` null `; minimum: ` 0 `; maximum: ` 1000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` envelopes ` | ` boolean \| null ` | No | Component envelopes (\`solid.bounding\_solid\` with \`component\`) are left out unless named (the default, false); true checks each one instead of the bodies inside it, and a body named inside one means it. An envelope is never paired with a body inside it. | default: ` null ` |
| ` min_volume ` | ` number \| null ` | No | Smaller overlaps count as contact, in mm³ (default 0.01). | default: ` null `; minimum: ` 0 `; maximum: ` 1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` nearest ` | ` number \| null ` | No | Each body of \`bodies\` gets its this many nearest others, 0 to 1000 (default 0); a fraction is rounded down. | default: ` null `; minimum: ` 0 `; maximum: ` 1000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` skip_within ` | ` enum ` | No | Pairs not to check: of bodies of one occurrence (\`occurrence\`), or inside one placed component, its subcomponents included (\`component\`). null checks every pair. | enum: ` ["occurrence", "component", null] ` |
| ` tolerance ` | ` number \| null ` | No | A gap below this is contact, 0, in mm: 0 to 1 (default 1e-6). | default: ` null `; minimum: ` 0 `; maximum: ` 1.0 `; exclusiveMaximum: ` 1000000000.0 ` |


### Structure: ` against `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "StringList": {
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
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Find the solid bodies that overlap, and those closer than `clearance`, in world placement.\nDistances are measured on the exact faces and edges; the meshes only rule pairs out. Mesh\nbodies aren't measured: each is listed in `unchecked`.",
  "properties": {
    "against": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Only pairs with one body in `bodies` and the other here."
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to check (default: every solid body but those in `against`)."
    },
    "clearance": {
      "default": null,
      "description": "Report pairs closer than this, in mm: 0 to 1 000 000 (default 0).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1000000.0,
      "minimum": 0,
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
    "min_volume": {
      "default": null,
      "description": "Smaller overlaps count as contact, in mm³ (default 0.01).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1000000000.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "nearest": {
      "default": null,
      "description": "Each body of `bodies` gets its this many nearest others, 0 to 1000 (default 0); a\nfraction is rounded down.",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1000.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "skip_within": {
      "description": "Pairs not to check: of bodies of one occurrence (`occurrence`), or inside one placed component, its subcomponents included (`component`). null checks every pair.",
      "enum": [
        "occurrence",
        "component",
        null
      ]
    },
    "tolerance": {
      "default": null,
      "description": "A gap below this is contact, 0, in mm: 0 to 1 (default 1e-6).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "ClearanceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.clearance\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many solid bodies were checked. | minimum: ` 0 `; format: ` "uint" ` |
| ` ms ` | ` number ` | Yes | How long it took (ms). | format: ` "double" ` |
| ` near ` | ` array ` of ([` NearPair `](#output-json-schema-type-nearpair)) | Yes | Pairs closer than \`clearance\`, nearest first; a pair in contact is at 0. |  |
| ` nearest ` | ` object ` | Yes | With \`nearest\`: each body of \`bodies\`, with its nearest others (pairs in \`unchecked\` are omitted). |  |
| ` overlaps ` | ` array ` of ([` Overlap `](#output-json-schema-type-overlap)) | Yes | Pairs that share at least \`min\_volume\`. |  |
| ` pairs_checked ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_pruned ` | ` integer ` | Yes | Pairs ruled out by their boxes. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_reused ` | ` integer ` | Yes | Of those, the pairs measured by an earlier call: neither body changed or moved since. | minimum: ` 0 `; format: ` "uint" ` |
| ` truncated ` | ` boolean ` | Yes | Whether there were more pairs than one call measures. |  |
| ` unchecked ` | ` array ` of ([` Unchecked `](#output-json-schema-type-unchecked)) | Yes | Pairs whose overlap couldn't be worked out, and each mesh body, which isn't measured (\`b\` is then \`null\`). |  |
| ` unchecked_count ` | ` integer ` | Yes | Number of entries in \`unchecked\`: non-zero means the check is incomplete, so empty \`overlaps\` must not be read as clean while this is greater than 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` near `

- ` Array item ` — [` NearPair `](#output-json-schema-type-nearpair)

### Structure: ` overlaps `

- ` Array item ` — [` Overlap `](#output-json-schema-type-overlap)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unchecked `

- ` Array item ` — [` Unchecked `](#output-json-schema-type-unchecked)

### Referenced types

#### Output JSON Schema type NearPair

` object `

Two bodies closer than \`clearance\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` distance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` from ` | ` array ` of (` number `) | Yes | The nearest point on \`a\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` to ` | ` array ` of (` number `) | Yes | The nearest point on \`b\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` exact ` | ` boolean \| null ` | No | \`false\` when measured on the meshes; absent when measured on the exact faces and edges. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` overlap_mm3 ` | ` number \| null ` | No | For a contact: the volume they share, below \`min\_volume\` (mm³). | format: ` "double" ` |


#### Output JSON Schema type Neighbour

` object `

One of a body's nearest others.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` distance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Overlap

` object `

Two bodies that overlap.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` area_mm2 ` | ` number ` | Yes | The area of the shared volume's surface (mm²). | format: ` "double" ` |
| ` b ` | ` string ` | Yes |  |  |
| ` bbox ` | [` OverlapBounds `](#output-json-schema-type-overlapbounds) | Yes |  |  |
| ` center ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` volume_mm3 ` | ` number ` | Yes | The volume they share (mm³). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OverlapBounds

` object `

A box, by its corners.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Unchecked

` object `

A pair, or a mesh body, that wasn't measured.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string \| null ` | Yes | The other body; \`null\` for a mesh body. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` distance_mm ` | ` number \| null ` | No | Non-boolean minimum distance between the pair (mm), when overlap could not be worked out but the boundary distance was still computable; absent for mesh bodies or when distance could not be computed. | format: ` "double" ` |
| ` exact ` | ` boolean \| null ` | No | \`false\` when \`distance\_mm\` was measured on the meshes; absent when measured on the exact faces and edges or when \`distance\_mm\` is absent. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "NearPair": {
      "description": "Two bodies closer than `clearance`.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "distance_mm": {
          "format": "double",
          "type": "number"
        },
        "exact": {
          "description": "`false` when measured on the meshes; absent when measured on the exact faces and edges.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "description": "The nearest point on `a`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "overlap_mm3": {
          "description": "For a contact: the volume they share, below `min_volume` (mm³).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "to": {
          "description": "The nearest point on `b`.",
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
        "a",
        "b",
        "distance_mm",
        "from",
        "to"
      ],
      "type": "object"
    },
    "Neighbour": {
      "description": "One of a body's nearest others.",
      "properties": {
        "body": {
          "type": "string"
        },
        "distance_mm": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "distance_mm"
      ],
      "type": "object"
    },
    "Overlap": {
      "description": "Two bodies that overlap.",
      "properties": {
        "a": {
          "type": "string"
        },
        "area_mm2": {
          "description": "The area of the shared volume's surface (mm²).",
          "format": "double",
          "type": "number"
        },
        "b": {
          "type": "string"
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
        "center"
      ],
      "type": "object"
    },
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
    "Unchecked": {
      "description": "A pair, or a mesh body, that wasn't measured.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "description": "The other body; `null` for a mesh body.",
          "type": [
            "string",
            "null"
          ]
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
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.clearance` returns.",
  "properties": {
    "bodies": {
      "description": "How many solid bodies were checked.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ms": {
      "description": "How long it took (ms).",
      "format": "double",
      "type": "number"
    },
    "near": {
      "description": "Pairs closer than `clearance`, nearest first; a pair in contact is at 0.",
      "items": {
        "$ref": "#/$defs/NearPair"
      },
      "type": "array"
    },
    "nearest": {
      "additionalProperties": {
        "items": {
          "$ref": "#/$defs/Neighbour"
        },
        "type": "array"
      },
      "description": "With `nearest`: each body of `bodies`, with its nearest others (pairs in `unchecked` are\nomitted).",
      "type": "object"
    },
    "overlaps": {
      "description": "Pairs that share at least `min_volume`.",
      "items": {
        "$ref": "#/$defs/Overlap"
      },
      "type": "array"
    },
    "pairs_checked": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_pruned": {
      "description": "Pairs ruled out by their boxes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_reused": {
      "description": "Of those, the pairs measured by an earlier call: neither body changed or moved since.",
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
    "truncated": {
      "description": "Whether there were more pairs than one call measures.",
      "type": "boolean"
    },
    "unchecked": {
      "description": "Pairs whose overlap couldn't be worked out, and each mesh body, which isn't measured\n(`b` is then `null`).",
      "items": {
        "$ref": "#/$defs/Unchecked"
      },
      "type": "array"
    },
    "unchecked_count": {
      "description": "Number of entries in `unchecked`: non-zero means the check is incomplete, so empty\n`overlaps` must not be read as clean while this is greater than 0.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "overlaps",
    "near",
    "nearest",
    "unchecked",
    "unchecked_count",
    "bodies",
    "pairs_checked",
    "pairs_reused",
    "pairs_pruned",
    "truncated",
    "ms"
  ],
  "title": "Clearance",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names] (default: every solid body, in world placement, but those in `against`; mesh bodies are not measured); against?: [names] (only pairs with one body in `bodies` and the other here); min_volume?: mm³ (default 0.01: smaller overlaps count as contact); clearance?: mm (default 0: report pairs closer than this); nearest?: n (each body of `bodies` gets its n nearest others); skip_within?: "occurrence" (pairs of bodies of one occurrence) | "component" (pairs of bodies inside one placed component, its subcomponents included) | null; envelopes?: bool (default false: component envelopes, solid.bounding_solid with `component`, are left out unless named; true: each is checked instead of the bodies inside it, and a body named inside one means it; an envelope is never paired with a body inside it); tolerance?: mm (default 1e-6: a gap below it is contact, 0) → overlaps: [{a, b, volume_mm3, area_mm2, bbox, center}]; near: [{a, b, distance_mm, from, to, overlap_mm3?: a contact's shared volume below min_volume, exact?: false when measured on the meshes}], nearest by body (the same for pairs that overlap: 0); nearest: {body: [{body, distance_mm}]} (omits pairs in unchecked); unchecked: [{a, b, reason, distance_mm?, exact?}] (pairs whose overlap could not be worked out, with non-boolean minimum distance when computable and exact: false when measured on the meshes; each mesh body, STL/3MF/OBJ import, is not measured and is listed as {a: name, b: null, reason: "mesh body: not checked"}, also when named in `bodies` or `against`; the result's `bodies` counts the solid bodies only); unchecked_count (length of `unchecked`; non-zero means the check is incomplete); pairs_checked; pairs_reused (of those, measured by an earlier call: neither body changed or moved since); pairs_pruned (ruled out by their boxes); ms. Distances are measured on the exact faces and edges, the meshes only rule pairs out
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "inspect.clearance",
  "label": "Clearance",
  "panel": "",
  "params": "bodies?: [names] (default: every solid body, in world placement, but those in `against`; mesh bodies are not measured); against?: [names] (only pairs with one body in `bodies` and the other here); min_volume?: mm³ (default 0.01: smaller overlaps count as contact); clearance?: mm (default 0: report pairs closer than this); nearest?: n (each body of `bodies` gets its n nearest others); skip_within?: \"occurrence\" (pairs of bodies of one occurrence) | \"component\" (pairs of bodies inside one placed component, its subcomponents included) | null; envelopes?: bool (default false: component envelopes, solid.bounding_solid with `component`, are left out unless named; true: each is checked instead of the bodies inside it, and a body named inside one means it; an envelope is never paired with a body inside it); tolerance?: mm (default 1e-6: a gap below it is contact, 0) → overlaps: [{a, b, volume_mm3, area_mm2, bbox, center}]; near: [{a, b, distance_mm, from, to, overlap_mm3?: a contact's shared volume below min_volume, exact?: false when measured on the meshes}], nearest by body (the same for pairs that overlap: 0); nearest: {body: [{body, distance_mm}]} (omits pairs in unchecked); unchecked: [{a, b, reason, distance_mm?, exact?}] (pairs whose overlap could not be worked out, with non-boolean minimum distance when computable and exact: false when measured on the meshes; each mesh body, STL/3MF/OBJ import, is not measured and is listed as {a: name, b: null, reason: \"mesh body: not checked\"}, also when named in `bodies` or `against`; the result's `bodies` counts the solid bodies only); unchecked_count (length of `unchecked`; non-zero means the check is incomplete); pairs_checked; pairs_reused (of those, measured by an earlier call: neither body changed or moved since); pairs_pruned (ruled out by their boxes); ms. Distances are measured on the exact faces and edges, the meshes only rule pairs out",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/inspect.clearance.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/inspect.clearance.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.clearance.md) | metadata changed | output: modified |
| [0.54.1](../../0.54.1/commands/inspect.clearance.md) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/inspect.clearance.md) | unchanged | unchanged |
| 0.52.0 (current) | metadata changed | output: modified |
| [0.50.0](../../0.50.0/commands/inspect.clearance.md) | metadata changed | output: modified |
| [0.49.0](../../0.49.0/commands/inspect.clearance.md) | metadata changed | output: modified |
| [0.48.1](../../0.48.1/commands/inspect.clearance.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.clearance.md) | metadata changed | input: modified |
| [0.43.0](../../0.43.0/commands/inspect.clearance.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.clearance.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
