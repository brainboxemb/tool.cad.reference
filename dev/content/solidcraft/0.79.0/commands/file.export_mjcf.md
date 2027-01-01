{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.export_mjcf",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.export_mjcf.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.export_mjcf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.export_mjcf.json)

## Input JSON Schema

Export the whole assembly as a MuJoCo model (MJCF, docs/mjcf.md), with an STL mesh for each body written next to it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The \`.xml\` file to write; the meshes go in its folder. |  |
| ` expand_linked ` | ` boolean \| null ` | No | Read the designs linked components name and put their bodies, joints, equality constraints for motion links, joint dynamics and physical overrides into the model, each element named behind its placement path. False keeps every linked component one welded body, as before. Default: false. | default: ` null ` |
| ` pose ` | [` RobotPose `](#input-json-schema-type-robotpose) \| ` null ` | No | The joint values the model is written at (its bodies' places and each joint's \`ref\`): \`current\`, or \`reference\` (every joint at its zero, moved into its limits, motion links applied). Default: current. |  |
| ` tendons ` | ` null ` \| ` boolean ` \| ` array ` of (` string `) | No | The cable routes written as spatial tendons through a site at each anchor: true for every route, or a list of route names. Default: none. | default: ` null ` |


### Structure: ` pose `

- ` anyOf 1 ` — [` RobotPose `](#input-json-schema-type-robotpose)
- ` anyOf 2 ` — ` null `

### Structure: ` tendons `

- ` anyOf 1 ` — ` null `
- ` anyOf 2 ` — ` boolean `
- ` anyOf 3 ` — ` array ` of (` string `): minItems: ` 1 `
    - ` Array item ` — ` string `: minLength: ` 1 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Referenced types

#### Input JSON Schema type RobotPose

` "current" ` \| ` "reference" `

The joint values a robot file is written at (\`pose\`).

- ` oneOf 1 ` — ` "current" `: The design as it is now.
- ` oneOf 2 ` — ` "reference" `: Every joint at its zero, moved into its limits, motion links applied.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "RobotPose": {
      "description": "The joint values a robot file is written at (`pose`).",
      "oneOf": [
        {
          "const": "current",
          "description": "The design as it is now.",
          "type": "string"
        },
        {
          "const": "reference",
          "description": "Every joint at its zero, moved into its limits, motion links applied.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export the whole assembly as a MuJoCo model (MJCF, docs/mjcf.md), with an STL mesh for each\nbody written next to it.",
  "properties": {
    "expand_linked": {
      "default": null,
      "description": "Read the designs linked components name and put their bodies, joints, equality constraints\nfor motion links, joint dynamics and physical overrides into the model, each element named\nbehind its placement path. False keeps every linked component one welded body, as before.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "path": {
      "description": "The `.xml` file to write; the meshes go in its folder.",
      "type": "string"
    },
    "pose": {
      "anyOf": [
        {
          "$ref": "#/$defs/RobotPose"
        },
        {
          "type": "null"
        }
      ],
      "description": "The joint values the model is written at (its bodies' places and each joint's `ref`):\n`current`, or `reference` (every joint at its zero, moved into its limits, motion links\napplied). Default: current."
    },
    "tendons": {
      "anyOf": [
        {
          "type": "null"
        },
        {
          "type": "boolean"
        },
        {
          "items": {
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          },
          "minItems": 1,
          "type": "array"
        }
      ],
      "default": null,
      "description": "The cable routes written as spatial tendons through a site at each anchor: true for every\nroute, or a list of route names. Default: none."
    }
  },
  "required": [
    "path"
  ],
  "title": "ExportMjcfParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.export\_mjcf\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many bodies (not counting the world), joints and equality constraints the model has. | minimum: ` 0 `; format: ` "uint" ` |
| ` equalities ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` files ` | ` array ` of (` string `) | Yes | Every file written, the meshes first and the \`.xml\` last. |  |
| ` format ` | ` string ` | Yes | Always Mjcf. |  |
| ` joints ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string ` | Yes | The \`.xml\` file written. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the export could not carry over as it is in the design. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` modelled_threads ` | ` integer \| null ` | No | \`file.export\` with \`model\_threads\`: how many thread features were modelled in the copy the files are written from (the same count as the other formats' replies). | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` report ` | [` RobotExportReport `](#output-json-schema-type-robotexportreport) \| ` null ` | No | The joints that came out of expanded linked designs, the joints left out with their reasons (a loop MJCF holds as a constraint is not one), and the components held as one welded block. Only when the call gave \`expand\_linked\` or \`pose\`. |  |


### Structure: ` files `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` report `

- ` anyOf 1 ` — [` RobotExportReport `](#output-json-schema-type-robotexportreport)
- ` anyOf 2 ` — ` null `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ExpandedJointReport

` object `

A joint of an expanded linked design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` string ` | Yes | The joint's own name in its design. |  |
| ` kind ` | ` string ` | Yes | The joint's kind in the design: \`revolute\`, \`slider\`, \`rigid\`... |  |
| ` name ` | ` string ` | Yes | The element's name in the file. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it came from, \`A/B\` for a design linked in \`B\` inside a design linked as \`A\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RobotExportReport

` object `

What a robot export (URDF, MJCF, SDF with its kinematics) did with the design's joints and linked designs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expanded ` | ` array ` of ([` ExpandedJointReport `](#output-json-schema-type-expandedjointreport)) | Yes | The joints that came out of expanded linked designs (\`expand\_linked\`). |  |
| ` skipped ` | ` array ` of ([` SkippedJointReport `](#output-json-schema-type-skippedjointreport)) | Yes | The joints the file does not hold as joints, and why: one that closes a loop (MJCF holds those it can as equality constraints), a relation with no joint of its own, a suppressed one, one whose origins do not resolve. |  |
| ` welded ` | ` array ` of ([` WeldedComponentReport `](#output-json-schema-type-weldedcomponentreport)) | Yes | The components held as one welded block: a linked design that was not expanded (with the reason), and a placement fixed where it is because no joint reaches it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SkippedJointReport

` object `

A joint a robot file leaves out or holds fixed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` string ` | Yes | The joint's name in its design. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it is in; empty for the design itself. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type WeldedComponentReport

` object `

A component the file holds as one welded block.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` string ` | Yes | The component's name, or the link's. |  |
| ` occurrence_path ` | ` string ` | Yes | The placement path of the linked design it is in; empty for the design itself. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ExpandedJointReport": {
      "description": "A joint of an expanded linked design.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's own name in its design.",
          "type": "string"
        },
        "kind": {
          "description": "The joint's kind in the design: `revolute`, `slider`, `rigid`...",
          "type": "string"
        },
        "name": {
          "description": "The element's name in the file.",
          "type": "string"
        },
        "occurrence_path": {
          "description": "The placement path of the linked design it came from, `A/B` for a design linked in `B`\ninside a design linked as `A`.",
          "type": "string"
        }
      },
      "required": [
        "name",
        "joint",
        "occurrence_path",
        "kind"
      ],
      "type": "object"
    },
    "RobotExportReport": {
      "description": "What a robot export (URDF, MJCF, SDF with its kinematics) did with the design's joints and\nlinked designs.",
      "properties": {
        "expanded": {
          "description": "The joints that came out of expanded linked designs (`expand_linked`).",
          "items": {
            "$ref": "#/$defs/ExpandedJointReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "The joints the file does not hold as joints, and why: one that closes a loop (MJCF holds\nthose it can as equality constraints), a relation with no joint of its own, a suppressed\none, one whose origins do not resolve.",
          "items": {
            "$ref": "#/$defs/SkippedJointReport"
          },
          "type": "array"
        },
        "welded": {
          "description": "The components held as one welded block: a linked design that was not expanded (with the\nreason), and a placement fixed where it is because no joint reaches it.",
          "items": {
            "$ref": "#/$defs/WeldedComponentReport"
          },
          "type": "array"
        }
      },
      "required": [
        "expanded",
        "skipped",
        "welded"
      ],
      "type": "object"
    },
    "SkippedJointReport": {
      "description": "A joint a robot file leaves out or holds fixed.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's name in its design.",
          "type": "string"
        },
        "occurrence_path": {
          "description": "The placement path of the linked design it is in; empty for the design itself.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "occurrence_path",
        "reason"
      ],
      "type": "object"
    },
    "WeldedComponentReport": {
      "description": "A component the file holds as one welded block.",
      "properties": {
        "component": {
          "description": "The component's name, or the link's.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence_path": {
          "description": "The placement path of the linked design it is in; empty for the design itself.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "component",
        "occurrence_path",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.export_mjcf` returns.",
  "properties": {
    "bodies": {
      "description": "How many bodies (not counting the world), joints and equality constraints the model has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "equalities": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "files": {
      "description": "Every file written, the meshes first and the `.xml` last.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "Always Mjcf.",
      "type": "string"
    },
    "joints": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "modelled_threads": {
      "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfiles are written from (the same count as the other formats' replies).",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The `.xml` file written.",
      "type": "string"
    },
    "report": {
      "anyOf": [
        {
          "$ref": "#/$defs/RobotExportReport"
        },
        {
          "type": "null"
        }
      ],
      "description": "The joints that came out of expanded linked designs, the joints left out with their\nreasons (a loop MJCF holds as a constraint is not one), and the components held as one\nwelded block. Only when the call gave `expand_linked` or `pose`."
    },
    "warnings": {
      "description": "What the export could not carry over as it is in the design.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "format",
    "files",
    "bodies",
    "joints",
    "equalities",
    "warnings"
  ],
  "title": "MjcfExportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path; expand_linked?: bool (default false: each linked component is one welded body; true: the bodies, joints, motion-link equality constraints, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the model, each element named behind its placement path; a design that cannot be read, links back to one being expanded or is nested more than 8 levels deep stays one welded body, with its reason in report); pose?: current|reference (default current: each joint at its current value; reference: every joint at its zero moved into its limits, motion links applied) → {path, format, files, bodies, joints, equalities, warnings, report?: {expanded, skipped, welded} (with expand_linked or pose)}: the whole assembly as a MuJoCo model, at its current joint values (or the reference pose), with STL meshes written next to it; docs/mjcf.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_mjcf",
  "label": "Export MJCF",
  "panel": "",
  "params": "path; expand_linked?: bool (default false: each linked component is one welded body; true: the bodies, joints, motion-link equality constraints, joint dynamics and mass overrides of the designs linked components name are read, through the folders you may use, and put in the model, each element named behind its placement path; a design that cannot be read, links back to one being expanded or is nested more than 8 levels deep stays one welded body, with its reason in report); pose?: current|reference (default current: each joint at its current value; reference: every joint at its zero moved into its limits, motion links applied) → {path, format, files, bodies, joints, equalities, warnings, report?: {expanded, skipped, welded} (with expand_linked or pose)}: the whole assembly as a MuJoCo model, at its current joint values (or the reference pose), with STL meshes written next to it; docs/mjcf.md",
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
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
