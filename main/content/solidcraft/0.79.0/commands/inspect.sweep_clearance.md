{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.sweep_clearance",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.sweep_clearance.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.sweep_clearance.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.sweep_clearance.json)

## Input JSON Schema

Slide an occurrence along a direction, or drive one of its joints, in steps, and report at each step which bodies it overlaps or comes closer to than \`clearance\`. The design is not changed: every position is tried on a copy. Give \`direction\` or \`joint\`, not both.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | ` number ` | Yes | Where the sweep starts (a distance along \`direction\`, or a joint value). | exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` occurrence ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The occurrence that moves: its id or name. |  |
| ` step ` | ` number ` | Yes | The distance between two tried positions, above 0; the last is \`to\`, even when it is not a whole number of steps away. At most 1000 positions. | exclusiveMinimum: ` 0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` to ` | ` number ` | Yes | Where the sweep ends. | exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` against ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | What the occurrence is checked against: bodies, or occurrences (each means the bodies under it), by name. Default: every other body. |  |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies of the occurrence that are checked, by name, or occurrences inside it: the rest of it moves with them and is neither checked nor an \`against\` body. Default: every body of the occurrence. A few bodies of a large moving occurrence cost far fewer pairs and boxes. |  |
| ` clearance ` | ` number \| null ` | No | A pair counts as in contact when it overlaps or is closer than this, in mm: 0 to 1 000 000 (default 0: overlaps only). | default: ` null `; minimum: ` 0 `; maximum: ` 1000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` contact_tolerance ` | ` number \| null ` | No | Refine the position of each pair's first contact by bisection between the last position that was clear and the first that was not, until the interval is no longer than this, in mm (or degrees for a joint that turns). | default: ` null `; maximum: ` 1000000.0 `; exclusiveMinimum: ` 0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` direction ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | The direction of a pure translation, \`\[x, y, z\]\`: \`from\`, \`to\` and \`step\` are then distances along it, in mm, from where the occurrence is. |  |
| ` ignore_after_contact ` | [` IgnoreList `](#input-json-schema-type-ignorelist) \| ` null ` | No | Bodies, occurrences or \`\[a, b\]\` pairs of them that are not reported after their first contact: such a pair is not tried again once it touched. |  |
| ` joint ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | The joint to drive instead: its id or name. \`from\`, \`to\` and \`step\` are then values of its first coordinate, as \`joint.drive\` takes them (degrees for an angle, mm for a distance). |  |


### Structure: ` against `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` Direction3 `](#input-json-schema-type-direction3)
- ` anyOf 2 ` — ` null `

### Structure: ` ignore_after_contact `

- ` anyOf 1 ` — [` IgnoreList `](#input-json-schema-type-ignorelist)
- ` anyOf 2 ` — ` null `

### Structure: ` joint `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type IgnoreList

` string ` \| ` array ` of (` string ` \| ` array ` of (` string `))

Names, and \[a, b\] pairs of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string ` \| ` array ` of (` string `)): maxItems: ` 10000 `
    - ` Array item ` — ` string ` \| ` array ` of (` string `)
        - ` anyOf 1 ` — ` string `
        - ` anyOf 2 ` — ` array ` of (` string `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` string `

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
    "Direction3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "IgnoreList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "items": {
                  "type": "string"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              }
            ]
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "Names, and [a, b] pairs of names."
    },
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
  "description": "Slide an occurrence along a direction, or drive one of its joints, in steps, and report at\neach step which bodies it overlaps or comes closer to than `clearance`. The design is not\nchanged: every position is tried on a copy. Give `direction` or `joint`, not both.",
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
      "description": "What the occurrence is checked against: bodies, or occurrences (each means the bodies\nunder it), by name. Default: every other body."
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
      "description": "The bodies of the occurrence that are checked, by name, or occurrences inside it: the rest\nof it moves with them and is neither checked nor an `against` body. Default: every body of\nthe occurrence. A few bodies of a large moving occurrence cost far fewer pairs and boxes."
    },
    "clearance": {
      "default": null,
      "description": "A pair counts as in contact when it overlaps or is closer than this, in mm: 0 to\n1 000 000 (default 0: overlaps only).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1000000.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "contact_tolerance": {
      "default": null,
      "description": "Refine the position of each pair's first contact by bisection between the last position\nthat was clear and the first that was not, until the interval is no longer than this, in mm\n(or degrees for a joint that turns).",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": 0,
      "maximum": 1000000.0,
      "type": [
        "number",
        "null"
      ]
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction3"
        },
        {
          "type": "null"
        }
      ],
      "description": "The direction of a pure translation, `[x, y, z]`: `from`, `to` and `step` are then\ndistances along it, in mm, from where the occurrence is."
    },
    "from": {
      "description": "Where the sweep starts (a distance along `direction`, or a joint value).",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    "ignore_after_contact": {
      "anyOf": [
        {
          "$ref": "#/$defs/IgnoreList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bodies, occurrences or `[a, b]` pairs of them that are not reported after their first\ncontact: such a pair is not tried again once it touched."
    },
    "joint": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "The joint to drive instead: its id or name. `from`, `to` and `step` are then values of\nits first coordinate, as `joint.drive` takes them (degrees for an angle, mm for a distance)."
    },
    "occurrence": {
      "$ref": "#/$defs/IdOrName",
      "description": "The occurrence that moves: its id or name."
    },
    "step": {
      "description": "The distance between two tried positions, above 0; the last is `to`, even when it is not\na whole number of steps away. At most 1000 positions.",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "to": {
      "description": "Where the sweep ends.",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    }
  },
  "required": [
    "occurrence",
    "from",
    "to",
    "step"
  ],
  "title": "SweepClearanceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.sweep\_clearance\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` elapsed_ms ` | ` number ` | Yes | How long it took (ms). | format: ` "double" ` |
| ` measurements ` | ` integer ` | Yes | How many pair measurements were made in all (a pair at a position, bisection included). | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs ` | ` array ` of ([` SweepPair `](#output-json-schema-type-sweeppair)) | Yes | The pairs tested (a body of the moving occurrence and another body), the nearest first. |  |
| ` pairs_culled ` | ` integer ` | Yes | How many pairs were left out because their swept boxes stay apart by more than the clearance. | minimum: ` 0 `; format: ` "uint" ` |
| ` pairs_tested ` | ` integer ` | Yes | How many pairs were tested: those whose swept boxes meet. | minimum: ` 0 `; format: ` "uint" ` |
| ` sampling ` | ` string ` | Yes | What was measured, always the same in kind: only the positions tried (how many, at most how far apart), so a closer pass between two positions is not ruled out. |  |
| ` steps ` | ` integer ` | Yes | How many positions the sweep tried. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` intended ` | ` array ` of ([` DeclaredPair `](#output-json-schema-type-declaredpair)) | No | The pairs declared intended, for the session (\`inspect.interference\`'s \`exclude\_pairs\` with a reason) or saved in the design (\`assembly.intended\_contact.add\`): not tested. Absent when none. |  |
| ` not_checked ` | ` array ` of (` string `) | No | The bodies of the moving occurrence that \`bodies\` left out: they move with it, but none of their pairs was tested. Absent when \`bodies\` is not given or names them all. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` refinement_truncated ` | ` boolean ` | No | Present, true, when the measurements ran out before every \`first\_contact\` was refined to \`contact\_tolerance\`. |  |


### Structure: ` intended `

- ` Array item ` — [` DeclaredPair `](#output-json-schema-type-declaredpair)

### Structure: ` not_checked `

- ` Array item ` — ` string `

### Structure: ` pairs `

- ` Array item ` — [` SweepPair `](#output-json-schema-type-sweeppair)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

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


#### Output JSON Schema type SweepPair

` object `

One pair over the sweep.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The body of the moving occurrence. |  |
| ` at ` | ` number \| null ` | Yes | The first position, along the sweep, where \`min\_clearance\` is reached. | format: ` "double" ` |
| ` b ` | ` string ` | Yes | The other body. |  |
| ` first_contact ` | ` number \| null ` | Yes | Where they first touch: the first tried position in contact, refined by bisection with \`contact\_tolerance\` (the middle of the last interval); \`null\` when they never touch. | format: ` "double" ` |
| ` min_clearance ` | ` number \| null ` | Yes | The least distance between them over the positions tried, in mm (0 when they overlap or touch); \`null\` when no position could be measured. | format: ` "double" ` |
| ` overlap_intervals ` | ` array ` of (` array ` of (` number `)) | Yes | The runs of consecutive tried positions where they overlap or are closer than \`clearance\`: \`\[first, last\]\` in sweep order. |  |
| ` unchecked_steps ` | ` integer ` | Yes | How many positions could not be measured for this pair. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` from ` | ` array \| null ` | No | Where the two bodies are nearest at \`at\`: the point on \`a\`, in world coordinates (as \`inspect.clearance\`'s \`near\[\].from\`). Absent when they overlap there or it is not known. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` to ` | ` array \| null ` | No | The point on \`b\` that is nearest to \`from\`, in world coordinates. | minItems: ` 3 `; maxItems: ` 3 ` |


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
    "SweepPair": {
      "description": "One pair over the sweep.",
      "properties": {
        "a": {
          "description": "The body of the moving occurrence.",
          "type": "string"
        },
        "at": {
          "description": "The first position, along the sweep, where `min_clearance` is reached.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "b": {
          "description": "The other body.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "first_contact": {
          "description": "Where they first touch: the first tried position in contact, refined by bisection with\n`contact_tolerance` (the middle of the last interval); `null` when they never touch.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "from": {
          "description": "Where the two bodies are nearest at `at`: the point on `a`, in world coordinates (as\n`inspect.clearance`'s `near[].from`). Absent when they overlap there or it is not known.",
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
        "min_clearance": {
          "description": "The least distance between them over the positions tried, in mm (0 when they overlap or\ntouch); `null` when no position could be measured.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "overlap_intervals": {
          "description": "The runs of consecutive tried positions where they overlap or are closer than `clearance`:\n`[first, last]` in sweep order.",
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
        "to": {
          "description": "The point on `b` that is nearest to `from`, in world coordinates.",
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
        "unchecked_steps": {
          "description": "How many positions could not be measured for this pair.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "a",
        "b",
        "min_clearance",
        "at",
        "overlap_intervals",
        "first_contact",
        "unchecked_steps"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.sweep_clearance` returns.",
  "properties": {
    "elapsed_ms": {
      "description": "How long it took (ms).",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "intended": {
      "description": "The pairs declared intended, for the session (`inspect.interference`'s `exclude_pairs`\nwith a reason) or saved in the design (`assembly.intended_contact.add`): not tested.\nAbsent when none.",
      "items": {
        "$ref": "#/$defs/DeclaredPair"
      },
      "type": "array"
    },
    "measurements": {
      "description": "How many pair measurements were made in all (a pair at a position, bisection included).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "not_checked": {
      "description": "The bodies of the moving occurrence that `bodies` left out: they move with it, but none\nof their pairs was tested. Absent when `bodies` is not given or names them all.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pairs": {
      "description": "The pairs tested (a body of the moving occurrence and another body), the nearest first.",
      "items": {
        "$ref": "#/$defs/SweepPair"
      },
      "type": "array"
    },
    "pairs_culled": {
      "description": "How many pairs were left out because their swept boxes stay apart by more than the\nclearance.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pairs_tested": {
      "description": "How many pairs were tested: those whose swept boxes meet.",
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
    "refinement_truncated": {
      "description": "Present, true, when the measurements ran out before every `first_contact` was refined to\n`contact_tolerance`.",
      "type": "boolean"
    },
    "sampling": {
      "description": "What was measured, always the same in kind: only the positions tried (how many, at most\nhow far apart), so a closer pass between two positions is not ruled out.",
      "type": "string"
    },
    "steps": {
      "description": "How many positions the sweep tried.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "pairs",
    "steps",
    "pairs_tested",
    "pairs_culled",
    "measurements",
    "elapsed_ms",
    "sampling"
  ],
  "title": "SweepClearance",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence: id|name (the occurrence that moves); direction?: [x,y,z] (a pure translation: from, to and step are distances along it in mm, from where the occurrence is) or joint?: id|name (drive that joint instead: from, to and step are values of its first coordinate, as joint.drive takes them, degrees or mm; exactly one of direction and joint); from: number; to: number; step: number above 0 (the positions tried are from, from ± step, … and to; at most 1000); bodies?: [bodies of the occurrence, or occurrences inside it] (the moving bodies checked; the rest of it moves with them and is not checked; default: all of them); against?: [bodies or occurrences] (default: every other body); clearance?: mm (default 0: a pair is in contact when it overlaps; with a clearance, also when closer than it); contact_tolerance?: above 0 (refine each pair's first contact by bisection between the last clear position and the first in contact until the interval is no longer than this); ignore_after_contact?: [body, occurrence or [a, b] pair] (such pairs are not tried again after their first contact) → pairs: [{a (a body of the occurrence), b, min_clearance (least distance over the positions, 0 when they overlap or touch; null when none could be measured), at (the first position where it is reached), overlap_intervals: [[first, last]…] (runs of consecutive positions in contact, in sweep order), first_contact (the first position in contact, refined with contact_tolerance; null when never), unchecked_steps, from, to (where the two bodies are nearest at `at`: the point on a and on b, in world coordinates; absent when they overlap there)}] (the nearest first); not_checked?: [bodies of the moving occurrence that `bodies` left out: they move with it but none of their pairs was tested; omitted when none]; intended?: [{a, b, reason}] (pairs declared intended, for the session or saved in the design with assembly.intended_contact.add: not tested); steps (positions tried); pairs_tested; pairs_culled (left out: their boxes, swept over the whole travel, stay farther apart than the clearance); measurements; refinement_truncated (only when true: the measurements ran out before every first_contact reached contact_tolerance, so some are the middle of a wider interval); elapsed_ms. Each position is tried on a copy: the design is not changed; contact sets do not stop a joint
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "inspect.sweep_clearance",
  "label": "Sweep Clearance",
  "panel": "",
  "params": "occurrence: id|name (the occurrence that moves); direction?: [x,y,z] (a pure translation: from, to and step are distances along it in mm, from where the occurrence is) or joint?: id|name (drive that joint instead: from, to and step are values of its first coordinate, as joint.drive takes them, degrees or mm; exactly one of direction and joint); from: number; to: number; step: number above 0 (the positions tried are from, from ± step, … and to; at most 1000); bodies?: [bodies of the occurrence, or occurrences inside it] (the moving bodies checked; the rest of it moves with them and is not checked; default: all of them); against?: [bodies or occurrences] (default: every other body); clearance?: mm (default 0: a pair is in contact when it overlaps; with a clearance, also when closer than it); contact_tolerance?: above 0 (refine each pair's first contact by bisection between the last clear position and the first in contact until the interval is no longer than this); ignore_after_contact?: [body, occurrence or [a, b] pair] (such pairs are not tried again after their first contact) → pairs: [{a (a body of the occurrence), b, min_clearance (least distance over the positions, 0 when they overlap or touch; null when none could be measured), at (the first position where it is reached), overlap_intervals: [[first, last]…] (runs of consecutive positions in contact, in sweep order), first_contact (the first position in contact, refined with contact_tolerance; null when never), unchecked_steps, from, to (where the two bodies are nearest at `at`: the point on a and on b, in world coordinates; absent when they overlap there)}] (the nearest first); not_checked?: [bodies of the moving occurrence that `bodies` left out: they move with it but none of their pairs was tested; omitted when none]; intended?: [{a, b, reason}] (pairs declared intended, for the session or saved in the design with assembly.intended_contact.add: not tested); steps (positions tried); pairs_tested; pairs_culled (left out: their boxes, swept over the whole travel, stay farther apart than the clearance); measurements; refinement_truncated (only when true: the measurements ran out before every first_contact reached contact_tolerance, so some are the middle of a wider interval); elapsed_ms. Each position is tried on a copy: the design is not changed; contact sets do not stop a joint",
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
