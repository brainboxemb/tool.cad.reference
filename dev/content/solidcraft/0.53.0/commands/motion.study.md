{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "motion.study",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/motion.study.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/motion.study.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/motion.study.json)

## Input JSON Schema

Make a motion study, which drives joints along a timeline of steps: each key gives one value of one joint at some steps, linear in between and held before the first and after the last. With \`study\`, change that study instead. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` keys ` | ` array ` of (` object `) | No | The study's keys, replacing any it has (at most 1000). Each drives one value of one joint: \`joint\` by id or name, \`index\` the value (0 for a revolute's angle; default 0), \`points\` as \[step, value\] pairs (1 to 10 000), a value being degrees for an angle and mm for a distance, or an expression (parameter expressions are stored and re-evaluated on parameter and configuration changes), and optional parallel \`expressions\` (\`null\` for plain numbers) so \`motion.list\` keys round-trip unchanged. | maxItems: ` 1000 ` |
| ` name ` | ` string \| null ` | No | The study's name; blank text keeps it. Default for a new one: "Motion Study" and the first number no study's name has. | default: ` null ` |
| ` steps ` | ` number ` | No | How many steps the timeline has: 1 to 100 000 (a fraction rounds). Default for a new one: 100. | minimum: ` 1 `; maximum: ` 100000 `; format: ` "double" ` |
| ` study ` | ` number \| string ` | No | A study to change, by id (a number) or name; left out, a new one is made. |  |


### Structure: ` keys `

- ` Array item ` — ` object `
    - ` expressions ` — ` array ` of (` string \| null `): Optional expressions parallel to \`points\` (\`null\` for a plain number), matching \`motion.list\` so listed keys round-trip unchanged. minItems: ` 1 `; maxItems: ` 10000 `
        - ` Array item ` — ` string \| null `
    - ` index ` — ` integer `: minimum: ` 0 `
    - ` joint ` — ` number \| string ` (required in this object)
    - ` points ` — ` array ` of (` array<not specified> `) (required in this object): minItems: ` 1 `; maxItems: ` 10000 `
        - ` Array item ` — ` array<not specified> `: minItems: ` 2 `
            - ` Item 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
            - ` Item 2 ` — ` number ` \| ` string `
                - Further nesting: see exact JSON Schema.

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make a motion study, which drives joints along a timeline of steps: each key gives one value of\none joint at some steps, linear in between and held before the first and after the last. With\n`study`, change that study instead. One undo step.",
  "properties": {
    "keys": {
      "description": "The study's keys, replacing any it has (at most 1000). Each drives one value of one joint: `joint` by id or name, `index` the value (0 for a revolute's angle; default 0), `points` as [step, value] pairs (1 to 10 000), a value being degrees for an angle and mm for a distance, or an expression (parameter expressions are stored and re-evaluated on parameter and configuration changes), and optional parallel `expressions` (`null` for plain numbers) so `motion.list` keys round-trip unchanged.",
      "items": {
        "properties": {
          "expressions": {
            "description": "Optional expressions parallel to `points` (`null` for a plain number), matching `motion.list` so listed keys round-trip unchanged.",
            "items": {
              "type": [
                "string",
                "null"
              ]
            },
            "maxItems": 10000,
            "minItems": 1,
            "type": "array"
          },
          "index": {
            "minimum": 0,
            "type": "integer"
          },
          "joint": {
            "type": [
              "number",
              "string"
            ]
          },
          "points": {
            "items": {
              "minItems": 2,
              "prefixItems": [
                {
                  "exclusiveMaximum": 1000000000.0,
                  "exclusiveMinimum": -1000000000.0,
                  "type": "number"
                },
                {
                  "anyOf": [
                    {
                      "exclusiveMaximum": 1000000000.0,
                      "exclusiveMinimum": -1000000000.0,
                      "type": "number"
                    },
                    {
                      "type": "string"
                    }
                  ]
                }
              ],
              "type": "array"
            },
            "maxItems": 10000,
            "minItems": 1,
            "type": "array"
          }
        },
        "required": [
          "joint",
          "points"
        ],
        "type": "object"
      },
      "maxItems": 1000,
      "type": "array"
    },
    "name": {
      "default": null,
      "description": "The study's name; blank text keeps it. Default for a new one: \"Motion Study\" and the first\nnumber no study's name has.",
      "type": [
        "string",
        "null"
      ]
    },
    "steps": {
      "description": "How many steps the timeline has: 1 to 100 000 (a fraction rounds). Default for a new one: 100.",
      "format": "double",
      "maximum": 100000,
      "minimum": 1,
      "type": "number"
    },
    "study": {
      "description": "A study to change, by id (a number) or name; left out, a new one is made.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "title": "MotionStudyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.study\` returns: the study made or changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` keys ` | ` integer ` | Yes | How many keys it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` steps ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` study ` | ` integer ` | Yes | The study's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.study` returns: the study made or changed.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "keys": {
      "description": "How many keys it has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "steps": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "study": {
      "description": "The study's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "study",
    "name",
    "steps",
    "keys"
  ],
  "title": "MotionStudySaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?; study? (edit an existing one); steps? (timeline length, default 100); keys: [{joint, index?, points: [[step, value], …], expressions?}] (values: degrees for angles, mm for distances, or expressions; optional `expressions` matches `points` in length with `null` for plain numbers so `motion.list` keys round-trip unchanged; expressions naming parameters are kept and re-evaluated when parameters or configurations change)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "play",
  "id": "motion.study",
  "label": "Motion Study",
  "panel": "ASSEMBLE",
  "params": "name?; study? (edit an existing one); steps? (timeline length, default 100); keys: [{joint, index?, points: [[step, value], …], expressions?}] (values: degrees for angles, mm for distances, or expressions; optional `expressions` matches `points` in length with `null` for plain numbers so `motion.list` keys round-trip unchanged; expressions naming parameters are kept and re-evaluated when parameters or configurations change)",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/motion.study.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/motion.study.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/motion.study.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/motion.study.md) | metadata changed | input: modified, output: modified |
| 0.53.0 (current) | metadata changed | input: modified |
| [0.52.0](../../0.52.0/commands/motion.study.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/motion.study.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/motion.study.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/motion.study.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/motion.study.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/motion.study.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/motion.study.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
