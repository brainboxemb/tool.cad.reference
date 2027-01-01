{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.add.json)

## Input JSON Schema

Append one recorded feature to the timeline, as the design file holds it, so every feature kind replays exactly: the same ids, names, parameter names and stored edge and face names (the steps \`timeline.export\_script\` writes). It goes at the timeline marker. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` RecordedFeature `](#input-json-schema-type-recordedfeature) | Yes | The feature, as a design file or \`timeline.inspect\` has it. |  |
| ` format ` | ` string \| null ` | No | The design format the feature is written in, as a design file's \`format\` names it (\`solidcraft/N\`). The format steps between it and this build's run on the feature, as they run on a design of that format as it opens, so a feature recorded by an older build keeps the result it had there (#34235). A replayed script gives each step that names none its \`about.format\`. A format newer than this build's has no steps to run here, and the feature is read as this build reads its own. Default: this build's format. |  |
| ` format_pending ` | ` array \| null ` | No | The pending format changes the feature already has, as a design file's \`format\_pending\` lists them (a replayed script's \`about.format\_pending\`); only with \`format\`. Default: none. | maxItems: ` 1000 ` |
| ` params ` | [` StepParams `](#input-json-schema-type-stepparams) | No | The model parameters its sketch dimensions use, each \{name, expression, unit?, comment?\}. Default: none. |  |


### Structure: ` format_pending `

- ` Array item ` — ` string `

### Referenced types

#### Input JSON Schema type RecordedFeature

` object `

A feature as the design file and timeline.inspect hold it: \{type, name?, id?, …\}. The name is kept even when another feature has it; the id is kept, and refused when another feature has it. \`design\_units\` (mm, cm, m, in or ft, as timeline.inspect gives it) says what arithmetic without a unit was typed in: \`1/4\` from a design in inches keeps its size in a design with other units. Without it, it is read in this design's units. Whether the rest is a feature is the command's to check.


#### Input JSON Schema type StepParams

` array ` of (` object `)

Model parameters the feature's sketch dimensions use. maxItems: ` 40000 `

- ` Array item ` — ` object `
    - ` comment ` — ` string \| null `
    - ` expression ` — ` string ` \| ` number ` (required in this object): Its value: a number or an expression that is not blank.
        - ` anyOf 1 ` — ` string `: pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `
        - ` anyOf 2 ` — ` number `
    - ` name ` — ` string ` (required in this object): The parameter's name.
    - ` unit ` — ` string \| null `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "RecordedFeature": {
      "description": "A feature as the design file and timeline.inspect hold it: {type, name?, id?, …}. The name is kept even when another feature has it; the id is kept, and refused when another feature has it. `design_units` (mm, cm, m, in or ft, as timeline.inspect gives it) says what arithmetic without a unit was typed in: `1/4` from a design in inches keeps its size in a design with other units. Without it, it is read in this design's units. Whether the rest is a feature is the command's to check.",
      "type": "object"
    },
    "StepParams": {
      "description": "Model parameters the feature's sketch dimensions use.",
      "items": {
        "properties": {
          "comment": {
            "type": [
              "string",
              "null"
            ]
          },
          "expression": {
            "anyOf": [
              {
                "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                "type": "string"
              },
              {
                "type": "number"
              }
            ],
            "description": "Its value: a number or an expression that is not blank."
          },
          "name": {
            "description": "The parameter's name.",
            "type": "string"
          },
          "unit": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "name",
          "expression"
        ],
        "type": "object"
      },
      "maxItems": 40000,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Append one recorded feature to the timeline, as the design file holds it, so every feature\nkind replays exactly: the same ids, names, parameter names and stored edge and face names (the\nsteps `timeline.export_script` writes). It goes at the timeline marker. One undo step.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/RecordedFeature",
      "description": "The feature, as a design file or `timeline.inspect` has it."
    },
    "format": {
      "description": "The design format the feature is written in, as a design file's `format` names it\n(`solidcraft/N`). The format steps between it and this build's run on the feature, as they\nrun on a design of that format as it opens, so a feature recorded by an older build keeps\nthe result it had there (#34235). A replayed script gives each step that names none its\n`about.format`. A format newer than this build's has no steps to run here, and the feature\nis read as this build reads its own. Default: this build's format.",
      "type": [
        "string",
        "null"
      ]
    },
    "format_pending": {
      "description": "The pending format changes the feature already has, as a design file's `format_pending`\nlists them (a replayed script's `about.format_pending`); only with `format`. Default: none.",
      "items": {
        "type": "string"
      },
      "maxItems": 1000,
      "type": [
        "array",
        "null"
      ]
    },
    "params": {
      "$ref": "#/$defs/StepParams",
      "description": "The model parameters its sketch dimensions use, each {name, expression, unit?, comment?}.\nDefault: none."
    }
  },
  "required": [
    "feature"
  ],
  "title": "AddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.add\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string \| null ` | Yes | Why it did not build, or null. |  |
| ` feature ` | ` integer ` | Yes | The new feature, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from building it, or null. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.add` returns.",
  "properties": {
    "error": {
      "description": "Why it did not build, or null.",
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "description": "The new feature, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warning": {
      "description": "A warning from building it, or null.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "error",
    "warning"
  ],
  "title": "AddResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: a feature as the design file and timeline.inspect hold it ({type, name?, id?, …}; the name is kept even when another feature has it, the id is kept and refused when another feature has it, so later steps can refer to them; design_units, which timeline.inspect gives, is the unit its arithmetic without one was typed in: 1/4 from a design in inches stays 1/4 in here); params?: [{name, expression, unit?, comment?}] (the model parameters its sketch dimensions use); format?: the design format the feature is written in (solidcraft/N, default this build's; the format steps from it run on the feature as they run on a design of that format as it opens; a replayed script gives each step its about.format; a newer format is read as this build's); format_pending?: [names] (the pending changes that format has, as a design file's format_pending; only with format); the feature goes at the marker → feature, name, error, warning
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "new",
  "id": "timeline.add",
  "label": "Add Recorded Feature",
  "panel": "",
  "params": "feature: a feature as the design file and timeline.inspect hold it ({type, name?, id?, …}; the name is kept even when another feature has it, the id is kept and refused when another feature has it, so later steps can refer to them; design_units, which timeline.inspect gives, is the unit its arithmetic without one was typed in: 1/4 from a design in inches stays 1/4 in here); params?: [{name, expression, unit?, comment?}] (the model parameters its sketch dimensions use); format?: the design format the feature is written in (solidcraft/N, default this build's; the format steps from it run on the feature as they run on a design of that format as it opens; a replayed script gives each step its about.format; a newer format is read as this build's); format_pending?: [names] (the pending changes that format has, as a design file's format_pending; only with format); the feature goes at the marker → feature, name, error, warning",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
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
