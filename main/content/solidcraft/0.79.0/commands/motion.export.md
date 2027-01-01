{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion.export",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/motion.export.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/motion.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/motion.export.json)

## Input JSON Schema

Export the occurrences' positions at evenly spaced steps of a motion study, as the reply or written to a file. It plays the study on a copy: the design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` study ` | ` number \| string ` | Yes | The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first. |  |
| ` path ` | ` string \| null ` | No | A file to write the samples to: CSV when it ends in \`.csv\` (one row per occurrence per sample), JSON otherwise. The reply then gives the path and the number of samples. Blank text is read as no path. Default: the reply carries the samples. | default: ` null ` |
| ` samples ` | ` number ` | No | How many samples, evenly spaced from the first step to the last: 2 to 10 000 (a fraction is cut to a whole number). Default: one per step, at most 10 000. | minimum: ` 2 `; maximum: ` 10000.0 ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export the occurrences' positions at evenly spaced steps of a motion study, as the reply or\nwritten to a file. It plays the study on a copy: the design is not changed.",
  "properties": {
    "path": {
      "default": null,
      "description": "A file to write the samples to: CSV when it ends in `.csv` (one row per occurrence per\nsample), JSON otherwise. The reply then gives the path and the number of samples. Blank\ntext is read as no path. Default: the reply carries the samples.",
      "type": [
        "string",
        "null"
      ]
    },
    "samples": {
      "description": "How many samples, evenly spaced from the first step to the last: 2 to 10 000 (a fraction is cut to a whole number). Default: one per step, at most 10 000.",
      "maximum": 10000.0,
      "minimum": 2,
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
  "title": "ExportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.export\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` unmoved ` | ` array ` of ([` UnmovedJoint `](#output-json-schema-type-unmovedjoint)) | No | The keyed joints that can move nothing (a picked face gone, a suppressed joint), as \`motion.play\` lists them: the parts they move stand still in every sample. |  |
| ` warnings ` | ` array ` of (` string `) | No | Rows the export could not give, and why; samples that a contact or a closed loop holds short of the study's keys; and samples that ask for a value beyond a joint's limits. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unmoved `

- ` Array item ` — [` UnmovedJoint `](#output-json-schema-type-unmovedjoint)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ContactStop

` object `

Where contact stopped the joints: two parts touched.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The two parts, by name. |  |
| ` b ` | ` string ` | Yes |  |  |
| ` fraction ` | ` number ` | Yes | How far the joints got towards the values asked for, from 0 to 1. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LoopStop

` object `

Where a closed loop of joints could no longer close.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fraction ` | ` number ` | Yes | How far the joints got towards the values asked for, from 0 to 1. | format: ` "double" ` |
| ` joint ` | ` string ` | Yes | The joint whose loop opens first, by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PartPose

` object `

Where an occurrence is placed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` string ` | Yes | The occurrence, by name. |  |
| ` pose ` | [` Pose `](#output-json-schema-type-pose) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Pose

` object `

A placement: its origin and axes, in world coordinates (mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` z ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudySample

` object `

One sample of an exported study.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` positions ` | ` array ` of ([` PartPose `](#output-json-schema-type-partpose)) | Yes | Where every occurrence is at that step. |  |
| ` step ` | ` number ` | Yes | The step played to. | format: ` "double" ` |
| ` stopped_by_contact ` | [` ContactStop `](#output-json-schema-type-contactstop) \| ` null ` | Yes | Where contact stopped the joints, or \`null\`. |  |
| ` stopped_by_loop ` | [` LoopStop `](#output-json-schema-type-loopstop) \| ` null ` | Yes | Where a loop stopped them, or \`null\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UnmovedJoint

` object `

A keyed joint that can move nothing, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | Yes | Its name, or \`null\` when the joint is gone. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ContactStop": {
      "description": "Where contact stopped the joints: two parts touched.",
      "properties": {
        "a": {
          "description": "The two parts, by name.",
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far the joints got towards the values asked for, from 0 to 1.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "fraction"
      ],
      "type": "object"
    },
    "LoopStop": {
      "description": "Where a closed loop of joints could no longer close.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far the joints got towards the values asked for, from 0 to 1.",
          "format": "double",
          "type": "number"
        },
        "joint": {
          "description": "The joint whose loop opens first, by name.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "fraction"
      ],
      "type": "object"
    },
    "PartPose": {
      "description": "Where an occurrence is placed.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence, by name.",
          "type": "string"
        },
        "pose": {
          "$ref": "#/$defs/Pose"
        }
      },
      "required": [
        "occurrence",
        "pose"
      ],
      "type": "object"
    },
    "Pose": {
      "description": "A placement: its origin and axes, in world coordinates (mm).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "x": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "y": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "z": {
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
        "origin",
        "x",
        "y",
        "z"
      ],
      "type": "object"
    },
    "StudySample": {
      "description": "One sample of an exported study.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "positions": {
          "description": "Where every occurrence is at that step.",
          "items": {
            "$ref": "#/$defs/PartPose"
          },
          "type": "array"
        },
        "step": {
          "description": "The step played to.",
          "format": "double",
          "type": "number"
        },
        "stopped_by_contact": {
          "anyOf": [
            {
              "$ref": "#/$defs/ContactStop"
            },
            {
              "type": "null"
            }
          ],
          "description": "Where contact stopped the joints, or `null`."
        },
        "stopped_by_loop": {
          "anyOf": [
            {
              "$ref": "#/$defs/LoopStop"
            },
            {
              "type": "null"
            }
          ],
          "description": "Where a loop stopped them, or `null`."
        }
      },
      "required": [
        "step",
        "stopped_by_contact",
        "stopped_by_loop",
        "positions"
      ],
      "type": "object"
    },
    "UnmovedJoint": {
      "description": "A keyed joint that can move nothing, and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name, or `null` when the joint is gone.",
          "type": [
            "string",
            "null"
          ]
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "Without `path`: the samples themselves.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "samples": {
          "items": {
            "$ref": "#/$defs/StudySample"
          },
          "type": "array"
        },
        "steps": {
          "description": "The study's number of steps.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "study": {
          "description": "The study's name.",
          "type": "string"
        }
      },
      "required": [
        "study",
        "steps",
        "samples"
      ],
      "type": "object"
    },
    {
      "description": "With `path`: the file written, and how many samples it holds.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "type": "string"
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "path",
        "samples"
      ],
      "type": "object"
    }
  ],
  "description": "What `motion.export` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "unmoved": {
      "description": "The keyed joints that can move nothing (a picked face gone, a suppressed joint), as\n`motion.play` lists them: the parts they move stand still in every sample.",
      "items": {
        "$ref": "#/$defs/UnmovedJoint"
      },
      "type": "array"
    },
    "warnings": {
      "description": "Rows the export could not give, and why; samples that a contact or a closed loop holds short\nof the study's keys; and samples that ask for a value beyond a joint's limits.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "StudyExported",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
study; samples? (default steps + 1); path? (.json or .csv) → occurrence positions per step, a part placed again with its sub-assembly named by its path, as `Sub:2/Part:1` (the design is not changed), warnings?: [string] (samples a contact or a closed loop holds short of the keys, and samples that ask for a value beyond a joint's limits: a CSV file does not say)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "motion.export",
  "label": "Export Motion Study",
  "panel": "",
  "params": "study; samples? (default steps + 1); path? (.json or .csv) → occurrence positions per step, a part placed again with its sub-assembly named by its path, as `Sub:2/Part:1` (the design is not changed), warnings?: [string] (samples a contact or a closed loop holds short of the keys, and samples that ask for a value beyond a joint's limits: a CSV file does not say)",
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
| 0.74.0 | metadata changed | output: modified |
| 0.73.0 | metadata changed | output: modified |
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
