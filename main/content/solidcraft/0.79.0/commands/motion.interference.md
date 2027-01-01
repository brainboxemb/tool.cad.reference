{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion.interference",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/motion.interference.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/motion.interference.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/motion.interference.json)

## Input JSON Schema

Play a motion study on a copy of the design and find the pairs of parts that pass into each other along it, with the steps where they overlap. Contact sets don't stop it. Parts are tested at the samples only: one that passes wholly through another between two samples is missed. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` study ` | ` number \| string ` | Yes | The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first. |  |
| ` against ` | [` Against `](#input-json-schema-type-against) \| ` null ` | No | Check the selected occurrences against these parts, or "\*" for the rest of the design. Default (or \`null\`): none. |  |
| ` budget_s ` | ` number \| null ` | No | The seconds the check may take (above 0, at most 86400), looked at between samples, for a mechanism that needs longer than the fixed work budget. Default (or \`null\`): that budget. | default: ` null `; maximum: ` 86400.0 `; exclusiveMinimum: ` 0 ` |
| ` contact_sets ` | ` boolean \| null ` | No | Check the pairs of the design's contact sets instead (not with \`occurrences\`). | default: ` null ` |
| ` exclude_pairs ` | ` array \| null ` | No | Pairs left out: \`\[a, b\]\`, each an occurrence id or name (all bodies under it) or a placed body name. Occurrence names take precedence. Default: none. |  |
| ` occurrences ` | [` PartList `](#input-json-schema-type-partlist) | No | The parts checked against each other (two or more, or one with \`against\`). A body whose shape follows the joints (a cable's, \`route.body\`) is rebuilt at every sample. Default: every occurrence. |  |
| ` samples ` | ` number ` | No | How many samples, from 2 to 1000 (rounded). Default: the study's steps + 1, at most 1000. With fewer than the study's steps + 1, however long it is, not every step is checked (the reply's \`note\`). | minimum: ` 2.0 `; maximum: ` 1000.0 ` |


### Structure: ` against `

- ` anyOf 1 ` — [` Against `](#input-json-schema-type-against)
- ` anyOf 2 ` — ` null `

### Structure: ` exclude_pairs `

- ` Array item ` — ` array ` of ([` ExcludeRef `](#input-json-schema-type-excluderef)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` ExcludeRef `](#input-json-schema-type-excluderef)

### Referenced types

#### Input JSON Schema type Against

[` PartList `](#input-json-schema-type-partlist) \| ` string `



- ` anyOf 1 ` — [` PartList `](#input-json-schema-type-partlist)
- ` anyOf 2 ` — ` string `: enum: ` ["*"] `

#### Input JSON Schema type ExcludeRef

` number \| string `

An occurrence id or name, or a placed body name.


#### Input JSON Schema type PartList

` array ` of (` number \| string `)

Occurrences by id or name, or 0 or root for the top-level bodies. maxItems: ` 10000 `

- ` Array item ` — ` number \| string `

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Play a motion study on a copy of the design and find the pairs of parts that pass into each\nother along it, with the steps where they overlap. Contact sets don't stop it. Parts are\ntested at the samples only: one that passes wholly through another between two samples is\nmissed. The design is not changed.",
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
      "description": "Check the selected occurrences against these parts, or \"*\" for the rest of the design.\nDefault (or `null`): none."
    },
    "budget_s": {
      "default": null,
      "description": "The seconds the check may take (above 0, at most 86400), looked at between samples, for\na mechanism that needs longer than the fixed work budget. Default (or `null`): that\nbudget.",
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
    "occurrences": {
      "$ref": "#/$defs/PartList",
      "description": "The parts checked against each other (two or more, or one with `against`). A body whose\nshape follows the joints (a cable's, `route.body`) is rebuilt at every sample. Default:\nevery occurrence."
    },
    "samples": {
      "description": "How many samples, from 2 to 1000 (rounded). Default: the study's steps + 1, at most\n1000. With fewer than the study's steps + 1, however long it is, not every step is\nchecked (the reply's `note`).",
      "maximum": 1000.0,
      "minimum": 2.0,
      "type": "number"
    },
    "study": {
      "description": "The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "study"
  ],
  "title": "InterferenceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.interference\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clear ` | ` boolean ` | Yes | Every sample was checked and no two parts collide. Never true when \`truncated\`, or when a cable could not be built at a sample (\`unbuilt\`). |  |
| ` collisions ` | ` array ` of ([` CollidingPair `](#output-json-schema-type-collidingpair)) | Yes | In the order they first collide. |  |
| ` pairs ` | ` integer ` | Yes | How many pairs of parts were checked. | minimum: ` 0 `; format: ` "uint" ` |
| ` samples ` | ` integer ` | Yes | How many samples were checked: a sample where a cable could not be built (\`unbuilt\`) is not. | minimum: ` 0 `; format: ` "uint" ` |
| ` steps ` | ` integer ` | Yes | Its steps. | minimum: ` 0 `; format: ` "uint32" ` |
| ` stopped_at ` | ` integer \| null ` | Yes | The sample it stopped at, or \`null\` when it played to the end. | minimum: ` 0 `; format: ` "uint" ` |
| ` stopped_by_loop ` | ` object \| null ` | Yes | The joint whose closed loop could no longer close (\`\{joint\}\`), or \`null\`. |  |
| ` study ` | ` string ` | Yes | The study's name. |  |
| ` truncated ` | ` boolean ` | Yes | The work budget, or \`budget\_s\`, ran out before the last sample. |  |
| ` budget_s ` | ` number \| null ` | No | The \`budget\_s\` given. | format: ` "double" ` |
| ` checked_to ` | ` number \| null ` | No | When \`truncated\`: the last step checked. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` intended ` | ` array ` of ([` DeclaredPair `](#output-json-schema-type-declaredpair)) | No | The pairs of bodies declared intended, for the session (\`inspect.interference\`'s \`exclude\_pairs\` with a reason) or saved in the design (\`assembly.intended\_contact.add\`): not checked, so they are never a collision. Absent when none. |  |
| ` note ` | ` string \| null ` | No | Present when the study is played at fewer poses than its steps + 1 (\`samples\`, at most 1000): how many, so not every step is checked, also when \`clear\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` unbuilt ` | ` array ` of ([` UnbuiltCable `](#output-json-schema-type-unbuiltcable)) | No | The Cable features (\`route.body\`) that could not be built at some samples, where the parts put their anchors: their cable was not checked there. Absent when none. |  |


### Structure: ` collisions `

- ` Array item ` — [` CollidingPair `](#output-json-schema-type-collidingpair)

### Structure: ` intended `

- ` Array item ` — [` DeclaredPair `](#output-json-schema-type-declaredpair)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unbuilt `

- ` Array item ` — [` UnbuiltCable `](#output-json-schema-type-unbuiltcable)

### Referenced types

#### Output JSON Schema type CollidingPair

` object `

One pair of parts that pass into each other along the study.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The two parts, the older occurrence first. |  |
| ` b ` | ` string ` | Yes |  |  |
| ` deepest_step ` | ` number \| null ` | Yes | The first step where they share the most volume, or \`null\` with \`not\_measured\`. | format: ` "double" ` |
| ` depth_mm ` | ` number ` | Yes | The greatest certified lower bound on penetration over the checked samples, in mm: 0 where a face has no depth bound and the exact shared volume alone found the overlap. | format: ` "double" ` |
| ` first_step ` | ` number \| null ` | Yes | The first and last study steps where they overlap. | format: ` "double" ` |
| ` last_step ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` not_measured ` | ` string \| null ` | Yes | Why the volume wasn't worked out at every sample they overlap, or \`null\`. |  |
| ` steps ` | ` array ` of (` array ` of (` number `)) | Yes | The step ranges where they overlap, \[from, to\]. |  |
| ` volume_mm3 ` | ` number \| null ` | Yes | The most volume they share at a sample, in mm³, worked out exactly from the bodies, or \`null\` with \`not\_measured\` (never an estimate). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DeclaredPair

` object `

A pair of bodies declared intended (#32248): left out of a check, with why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes | Why the two are meant to meet, as declared. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UnbuiltCable

` object `

A Cable feature that could not be built at some of a study's samples.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cable ` | ` string ` | Yes | The feature's name. |  |
| ` first_step ` | ` number ` | Yes | The first step where it could not be built. | format: ` "double" ` |
| ` reason ` | ` string ` | Yes | Why, at the first of them. |  |
| ` steps ` | ` array ` of (` array ` of (` number `)) | Yes | The ranges of steps where it could not be built, \`\[from, to\]\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CollidingPair": {
      "description": "One pair of parts that pass into each other along the study.",
      "properties": {
        "a": {
          "description": "The two parts, the older occurrence first.",
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "deepest_step": {
          "description": "The first step where they share the most volume, or `null` with `not_measured`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "depth_mm": {
          "description": "The greatest certified lower bound on penetration over the checked samples, in mm: 0 where\na face has no depth bound and the exact shared volume alone found the overlap.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "first_step": {
          "description": "The first and last study steps where they overlap.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "last_step": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "not_measured": {
          "description": "Why the volume wasn't worked out at every sample they overlap, or `null`.",
          "type": [
            "string",
            "null"
          ]
        },
        "steps": {
          "description": "The step ranges where they overlap, [from, to].",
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
        "volume_mm3": {
          "description": "The most volume they share at a sample, in mm³, worked out exactly from the bodies, or\n`null` with `not_measured` (never an estimate).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "a",
        "b",
        "first_step",
        "last_step",
        "steps",
        "depth_mm",
        "deepest_step",
        "volume_mm3",
        "not_measured"
      ],
      "type": "object"
    },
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
    "UnbuiltCable": {
      "description": "A Cable feature that could not be built at some of a study's samples.",
      "properties": {
        "cable": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "first_step": {
          "description": "The first step where it could not be built.",
          "format": "double",
          "type": "number"
        },
        "reason": {
          "description": "Why, at the first of them.",
          "type": "string"
        },
        "steps": {
          "description": "The ranges of steps where it could not be built, `[from, to]`.",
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
        }
      },
      "required": [
        "cable",
        "first_step",
        "steps",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.interference` returns.",
  "properties": {
    "budget_s": {
      "description": "The `budget_s` given.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "checked_to": {
      "description": "When `truncated`: the last step checked.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "clear": {
      "description": "Every sample was checked and no two parts collide. Never true when `truncated`, or\nwhen a cable could not be built at a sample (`unbuilt`).",
      "type": "boolean"
    },
    "collisions": {
      "description": "In the order they first collide.",
      "items": {
        "$ref": "#/$defs/CollidingPair"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "intended": {
      "description": "The pairs of bodies declared intended, for the session (`inspect.interference`'s\n`exclude_pairs` with a reason) or saved in the design (`assembly.intended_contact.add`):\nnot checked, so they are never a collision. Absent when none.",
      "items": {
        "$ref": "#/$defs/DeclaredPair"
      },
      "type": "array"
    },
    "note": {
      "description": "Present when the study is played at fewer poses than its steps + 1 (`samples`, at most\n1000): how many, so not every step is checked, also when `clear`.",
      "type": [
        "string",
        "null"
      ]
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
    "samples": {
      "description": "How many samples were checked: a sample where a cable could not be built (`unbuilt`)\nis not.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "steps": {
      "description": "Its steps.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "stopped_at": {
      "description": "The sample it stopped at, or `null` when it played to the end.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "stopped_by_loop": {
      "additionalProperties": true,
      "description": "The joint whose closed loop could no longer close (`{joint}`), or `null`.",
      "type": [
        "object",
        "null"
      ]
    },
    "study": {
      "description": "The study's name.",
      "type": "string"
    },
    "truncated": {
      "description": "The work budget, or `budget_s`, ran out before the last sample.",
      "type": "boolean"
    },
    "unbuilt": {
      "description": "The Cable features (`route.body`) that could not be built at some samples, where the\nparts put their anchors: their cable was not checked there. Absent when none.",
      "items": {
        "$ref": "#/$defs/UnbuiltCable"
      },
      "type": "array"
    }
  },
  "required": [
    "study",
    "steps",
    "clear",
    "collisions",
    "pairs",
    "samples",
    "truncated",
    "stopped_at",
    "stopped_by_loop"
  ],
  "title": "MotionInterference",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
study: id|name; occurrences?: [ids or names] (two or more, checked against each other; default every occurrence), with against?: [ids or names] (check only against these) or "*" (against the rest of the design), or contact_sets?: true (the pairs of the design's contact sets); exclude_pairs?: [[a, b]] (skip pairs by occurrence id or name, including descendants, or placed body name; occurrences take precedence); samples? (2…1000, default the study's steps + 1, at most 1000); budget_s?: seconds (above 0, at most 86400; default a fixed work budget): the time the check may take instead, looked at between samples, for a mechanism such as a gear train that needs longer → intended?: [{a, b, reason}] (pairs of bodies declared intended, for the session or saved in the design with assembly.intended_contact.add: not checked, never a collision); collisions: [{a, b, first_step, last_step, steps: [[from, to]…] (the step ranges where they overlap), volume_mm3 (the most volume they share at a sample, worked out exactly from the bodies), deepest_step (the first sample sharing that volume), not_measured (null, or why the volume was not worked out at every sample they overlap, such as a budget it ran past: then volume_mm3 and deepest_step are null, never an estimate), depth_mm (the greatest certified lower bound on penetration at the checked samples; 0 where a face has no depth bound and the shared volume alone found the overlap)}], clear (every sample checked and none collide; never while truncated; it says nothing of the steps between samples), note? (when the samples are fewer than the study's steps + 1: how many poses the study is played at, so not every step is checked), pairs (checked), samples (taken), truncated (the work budget, or budget_s, ran out; checked_to: the last step checked), budget_s (when given), stopped_at, stopped_by_loop. The study plays as motion.play plays it but contact sets do not stop it, on a copy (the design is not changed). Parts are tested at the samples only: one that passes wholly through another between two samples is missed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "motion.interference",
  "label": "Motion Interference",
  "panel": "",
  "params": "study: id|name; occurrences?: [ids or names] (two or more, checked against each other; default every occurrence), with against?: [ids or names] (check only against these) or \"*\" (against the rest of the design), or contact_sets?: true (the pairs of the design's contact sets); exclude_pairs?: [[a, b]] (skip pairs by occurrence id or name, including descendants, or placed body name; occurrences take precedence); samples? (2…1000, default the study's steps + 1, at most 1000); budget_s?: seconds (above 0, at most 86400; default a fixed work budget): the time the check may take instead, looked at between samples, for a mechanism such as a gear train that needs longer → intended?: [{a, b, reason}] (pairs of bodies declared intended, for the session or saved in the design with assembly.intended_contact.add: not checked, never a collision); collisions: [{a, b, first_step, last_step, steps: [[from, to]…] (the step ranges where they overlap), volume_mm3 (the most volume they share at a sample, worked out exactly from the bodies), deepest_step (the first sample sharing that volume), not_measured (null, or why the volume was not worked out at every sample they overlap, such as a budget it ran past: then volume_mm3 and deepest_step are null, never an estimate), depth_mm (the greatest certified lower bound on penetration at the checked samples; 0 where a face has no depth bound and the shared volume alone found the overlap)}], clear (every sample checked and none collide; never while truncated; it says nothing of the steps between samples), note? (when the samples are fewer than the study's steps + 1: how many poses the study is played at, so not every step is checked), pairs (checked), samples (taken), truncated (the work budget, or budget_s, ran out; checked_to: the last step checked), budget_s (when given), stopped_at, stopped_by_loop. The study plays as motion.play plays it but contact sets do not stop it, on a copy (the design is not changed). Parts are tested at the samples only: one that passes wholly through another between two samples is missed",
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified, output: modified |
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
