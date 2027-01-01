{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.check_body",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.check_body.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.check_body.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.check_body.json)

## Input JSON Schema

Check whether bodies are sound: what the kernel's own check refuses, faces that cross, open edges and very short edges. It repairs nothing and changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to check, by name. Default (or an empty list): every body of the design, hidden ones too. |  |
| ` tiny_mm ` | ` number \| null ` | No | An edge shorter than this is a \`short\_edge\`, in mm: above 0, at most 1000000. Default: 0.05. | default: ` null `; format: ` "double" ` |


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
  "description": "Check whether bodies are sound: what the kernel's own check refuses, faces that cross, open\nedges and very short edges. It repairs nothing and changes nothing.",
  "properties": {
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to check, by name. Default (or an empty list): every body of the design, hidden\nones too."
    },
    "tiny_mm": {
      "default": null,
      "description": "An edge shorter than this is a `short_edge`, in mm: above 0, at most 1000000. Default: 0.05.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "CheckBodyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.check\_body\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` CheckedBody `](#output-json-schema-type-checkedbody)) | Yes | Each body looked at, in the design's order or the order asked for. |  |
| ` complete ` | ` boolean ` | Yes | Whether every check ran on every body asked for. |  |
| ` verdict ` | [` Verdict `](#output-json-schema-type-verdict) \| ` null ` | Yes | \`sound\`, \`usable\` or \`errors\`; \`null\` when no error was found but the check is not complete: what was not checked is never called sound. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_checked ` | ` array ` of ([` NotChecked `](#output-json-schema-type-notchecked)) | No | What was not checked (left out when \`complete\`). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — [` CheckedBody `](#output-json-schema-type-checkedbody)

### Structure: ` not_checked `

- ` Array item ` — [` NotChecked `](#output-json-schema-type-notchecked)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` verdict `

- ` anyOf 1 ` — [` Verdict `](#output-json-schema-type-verdict)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type CheckedBody

` object `

What was found on one body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` closed ` | ` boolean ` | Yes | Whether every edge has faces on both sides. |  |
| ` errors ` | ` integer ` | Yes | How many errors it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` findings ` | ` array ` of ([` Finding `](#output-json-schema-type-finding)) | Yes | The findings, errors first: at most 200. |  |
| ` notes ` | ` integer ` | Yes | How many notes it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` findings_total ` | ` integer \| null ` | No | How many findings there are, when \`findings\` leaves some out. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Finding

` object `

One finding on a body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` FindingKind `](#output-json-schema-type-findingkind) | Yes | What it is: \`invalid\` (the kernel's check refuses the body), \`crossing\` (an edge runs through the inside of a face), \`open\_edge\` (a face on one side only), \`crowded\_edge\` (used more than twice) or \`short\_edge\` (shorter than \`tiny\_mm\`). |  |
| ` severity ` | [` Severity `](#output-json-schema-type-severity) | Yes | \`error\` or \`note\`. An open edge is an error on a body that should be closed and a note on a surface body. |  |
| ` why ` | ` string ` | Yes | Why it is listed, in words. |  |
| ` at ` | ` array \| null ` | No | Where it is, \`\[x, y, z\]\` in mm in the world: the middle of the edge, or the point where the faces cross. Left out for \`invalid\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edge ` | ` integer \| null ` | No | The edge's index in the body, as \`model.edges\` lists it. Left out where no edge is named. | minimum: ` 0 `; format: ` "uint" ` |
| ` face ` | ` integer \| null ` | No | The face's index in the body, as \`model.faces\` lists it. Left out where no face is named. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` length_mm ` | ` number \| null ` | No | The edge's exact length in mm, for an open, crowded or short edge. | format: ` "double" ` |


#### Output JSON Schema type FindingKind

` string `

What a finding is. (No doc on the variants: they would make the schema a \`oneOf\` of constants instead of a plain \`enum\`.); enum: ` ["invalid", "crossing", "open_edge", "crowded_edge", "short_edge"] `


#### Output JSON Schema type NotChecked

` object `

A body, or a part of its check, that was not done.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` why ` | ` string ` | Yes | What was not checked, and why. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Severity

` string `

How much a finding matters: an \`error\` makes the body unsound, a \`note\` is worth knowing. enum: ` ["error", "note"] `


#### Output JSON Schema type Verdict

` string `

The answer over every body checked: \`sound\` (nothing found), \`usable\` (notes only) or \`errors\` (at least one error). enum: ` ["sound", "usable", "errors"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckedBody": {
      "description": "What was found on one body.",
      "properties": {
        "body": {
          "description": "The body, by name.",
          "type": "string"
        },
        "closed": {
          "description": "Whether every edge has faces on both sides.",
          "type": "boolean"
        },
        "errors": {
          "description": "How many errors it has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "findings": {
          "description": "The findings, errors first: at most 200.",
          "items": {
            "$ref": "#/$defs/Finding"
          },
          "type": "array"
        },
        "findings_total": {
          "description": "How many findings there are, when `findings` leaves some out.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "notes": {
          "description": "How many notes it has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "body",
        "closed",
        "errors",
        "notes",
        "findings"
      ],
      "type": "object"
    },
    "Finding": {
      "description": "One finding on a body.",
      "properties": {
        "at": {
          "description": "Where it is, `[x, y, z]` in mm in the world: the middle of the edge, or the point where the\nfaces cross. Left out for `invalid`.",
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
        },
        "edge": {
          "description": "The edge's index in the body, as `model.edges` lists it. Left out where no edge is named.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "face": {
          "description": "The face's index in the body, as `model.faces` lists it. Left out where no face is named.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/FindingKind",
          "description": "What it is: `invalid` (the kernel's check refuses the body), `crossing` (an edge runs\nthrough the inside of a face), `open_edge` (a face on one side only), `crowded_edge` (used\nmore than twice) or `short_edge` (shorter than `tiny_mm`)."
        },
        "length_mm": {
          "description": "The edge's exact length in mm, for an open, crowded or short edge.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "severity": {
          "$ref": "#/$defs/Severity",
          "description": "`error` or `note`. An open edge is an error on a body that should be closed and a note on a\nsurface body."
        },
        "why": {
          "description": "Why it is listed, in words.",
          "type": "string"
        }
      },
      "required": [
        "kind",
        "severity",
        "why"
      ],
      "type": "object"
    },
    "FindingKind": {
      "description": "What a finding is. (No doc on the variants: they would make the schema a `oneOf` of constants\ninstead of a plain `enum`.)",
      "enum": [
        "invalid",
        "crossing",
        "open_edge",
        "crowded_edge",
        "short_edge"
      ],
      "type": "string"
    },
    "NotChecked": {
      "description": "A body, or a part of its check, that was not done.",
      "properties": {
        "body": {
          "description": "The body, by name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "why": {
          "description": "What was not checked, and why.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "why"
      ],
      "type": "object"
    },
    "Severity": {
      "description": "How much a finding matters: an `error` makes the body unsound, a `note` is worth knowing.",
      "enum": [
        "error",
        "note"
      ],
      "type": "string"
    },
    "Verdict": {
      "description": "The answer over every body checked: `sound` (nothing found), `usable` (notes only) or `errors`\n(at least one error).",
      "enum": [
        "sound",
        "usable",
        "errors"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.check_body` returns.",
  "properties": {
    "bodies": {
      "description": "Each body looked at, in the design's order or the order asked for.",
      "items": {
        "$ref": "#/$defs/CheckedBody"
      },
      "type": "array"
    },
    "complete": {
      "description": "Whether every check ran on every body asked for.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "not_checked": {
      "description": "What was not checked (left out when `complete`).",
      "items": {
        "$ref": "#/$defs/NotChecked"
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
    "verdict": {
      "anyOf": [
        {
          "$ref": "#/$defs/Verdict"
        },
        {
          "type": "null"
        }
      ],
      "description": "`sound`, `usable` or `errors`; `null` when no error was found but the check is not complete:\nwhat was not checked is never called sound."
    }
  },
  "required": [
    "verdict",
    "complete",
    "bodies"
  ],
  "title": "CheckBodyResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names] (default: every body of the design, hidden ones too); tiny_mm?: an edge shorter than this is a short_edge, default 0.05 → verdict: sound (nothing found) | usable (notes only) | errors | null (no error found, but not everything was checked), complete (every check ran on every body), bodies: [{body, closed (every edge has faces on both sides), errors, notes, findings: [{kind: invalid (the kernel's check refuses the body) | crossing (an edge runs through the inside of a face; the first one found) | open_edge (a face on one side only: an error on a body that should be closed, a note on a surface body) | crowded_edge (used more than twice) | short_edge, severity: error | note, edge?, face?, length_mm? (exact), at?: [x,y,z], why}] (errors first, at most 200), findings_total? (when the list is cut)}], not_checked?: [{body, why}] (a mesh body, or a check that could not run). Exact geometry only (reads only: nothing is repaired or changed)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.check_body",
  "label": "Check Body",
  "panel": "",
  "params": "bodies?: [names] (default: every body of the design, hidden ones too); tiny_mm?: an edge shorter than this is a short_edge, default 0.05 → verdict: sound (nothing found) | usable (notes only) | errors | null (no error found, but not everything was checked), complete (every check ran on every body), bodies: [{body, closed (every edge has faces on both sides), errors, notes, findings: [{kind: invalid (the kernel's check refuses the body) | crossing (an edge runs through the inside of a face; the first one found) | open_edge (a face on one side only: an error on a body that should be closed, a note on a surface body) | crowded_edge (used more than twice) | short_edge, severity: error | note, edge?, face?, length_mm? (exact), at?: [x,y,z], why}] (errors first, at most 200), findings_total? (when the list is cut)}], not_checked?: [{body, why}] (a mesh body, or a check that could not run). Exact geometry only (reads only: nothing is repaired or changed)",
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
| 0.75.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
