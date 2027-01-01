{
  "referenceBackend": "solidcraft",
  "referenceCategory": "diagnostics",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "diagnostics.validation",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/diagnostics.validation.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/diagnostics.validation.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/diagnostics.validation.json)

## Input JSON Schema

Read, or set, when SMLib's full check runs on the features computed from now on.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | [` ValidationMode `](#input-json-schema-type-validationmode) \| ` null ` | No | The mode to compute features under from now on. Default: leave it as it is. The results already there stand until their features are computed again (\`timeline.compute\_all\`). | default: ` null ` |
| ` prove ` | ` boolean ` | No | Check the bodies now: the faces built with Certify Geometry off are proved first, and the reply says what the proofs gave (\`proved\`). Default false. | default: ` false ` |


### Structure: ` mode `

- ` anyOf 1 ` — [` ValidationMode `](#input-json-schema-type-validationmode)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ValidationMode

` "each_step" ` \| ` "each_feature" ` \| ` "off" `

When SMLib's full check runs while features are computed.

- ` oneOf 1 ` — ` "each_step" `: After every sweep, boolean and blend inside a feature: a step whose result fails the check fails the feature there.
- ` oneOf 2 ` — ` "each_feature" `: Once per feature (the default): each body the feature makes or changes is checked before it is kept, and a body the check refuses fails the feature with the check's reason.
- ` oneOf 3 ` — ` "off" `: Never (experimental): a body the check would refuse is kept.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ValidationMode": {
      "description": "When SMLib's full check runs while features are computed.",
      "oneOf": [
        {
          "const": "each_step",
          "description": "After every sweep, boolean and blend inside a feature: a step whose result fails the\ncheck fails the feature there.",
          "type": "string"
        },
        {
          "const": "each_feature",
          "description": "Once per feature (the default): each body the feature makes or changes is checked before\nit is kept, and a body the check refuses fails the feature with the check's reason.",
          "type": "string"
        },
        {
          "const": "off",
          "description": "Never (experimental): a body the check would refuse is kept.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read, or set, when SMLib's full check runs on the features computed from now on.",
  "properties": {
    "mode": {
      "anyOf": [
        {
          "$ref": "#/$defs/ValidationMode"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The mode to compute features under from now on. Default: leave it as it is. The results\nalready there stand until their features are computed again (`timeline.compute_all`)."
    },
    "prove": {
      "default": false,
      "description": "Check the bodies now: the faces built with Certify Geometry off are proved first, and the\nreply says what the proofs gave (`proved`). Default false.",
      "type": "boolean"
    }
  },
  "title": "ValidationParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The reply of \`diagnostics.validation\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | [` ValidationMode `](#output-json-schema-type-validationmode) | Yes | The mode features are computed under now. |  |
| ` previous ` | [` ValidationMode `](#output-json-schema-type-validationmode) | Yes | The mode before this call. |  |
| ` crossings ` | ` array \| null ` | No | With \`prove\`: each body two of whose faces cross (an edge runs through the inside of a face), the first such edge found in each. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` proved ` | [` FacesProved `](#output-json-schema-type-facesproved) \| ` null ` | No | With \`prove\`: what proving the faces built with Certify Geometry off gave. |  |


### Structure: ` crossings `

- ` Array item ` — [` BodyCrossing `](#output-json-schema-type-bodycrossing)

### Structure: ` proved `

- ` anyOf 1 ` — [` FacesProved `](#output-json-schema-type-facesproved)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type BodyCrossing

` object `

A body two of whose faces cross: an edge of it runs through the inside of one of its faces.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | A point where the edge passes through the face, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` edge ` | ` integer \| null ` | Yes | The edge's index in the body (\`None\` where the body's record does not name it). | minimum: ` 0 `; format: ` "uint" ` |
| ` face ` | ` integer \| null ` | Yes | The face's index in the body (\`None\` where the body's record does not name it). | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FacesProved

` object `

What proving the faces built with Certify Geometry off gave, over every body of the design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | The bodies that had such faces. | minimum: ` 0 `; format: ` "uint" ` |
| ` checked ` | ` integer ` | Yes | Faces proved within looser bounds than they were built with. | minimum: ` 0 `; format: ` "uint" ` |
| ` proved ` | ` integer ` | Yes | Faces proved within the bounds they were built with. | minimum: ` 0 `; format: ` "uint" ` |
| ` unchecked ` | ` integer ` | Yes | Faces not proved: kept as built, still unchecked. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_proved ` | ` array ` of (` string `) | No | Each body with a face not proved, by name. |  |


#### Output JSON Schema type ValidationMode

` "each_step" ` \| ` "each_feature" ` \| ` "off" `

When SMLib's full check runs while features are computed.

- ` oneOf 1 ` — ` "each_step" `: After every sweep, boolean and blend inside a feature: a step whose result fails the check fails the feature there.
- ` oneOf 2 ` — ` "each_feature" `: Once per feature (the default): each body the feature makes or changes is checked before it is kept, and a body the check refuses fails the feature with the check's reason.
- ` oneOf 3 ` — ` "off" `: Never (experimental): a body the check would refuse is kept.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyCrossing": {
      "description": "A body two of whose faces cross: an edge of it runs through the inside of one of its faces.",
      "properties": {
        "at": {
          "description": "A point where the edge passes through the face, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "body": {
          "description": "The body, by name.",
          "type": "string"
        },
        "edge": {
          "description": "The edge's index in the body (`None` where the body's record does not name it).",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "face": {
          "description": "The face's index in the body (`None` where the body's record does not name it).",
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
        }
      },
      "required": [
        "body",
        "edge",
        "face",
        "at"
      ],
      "type": "object"
    },
    "FacesProved": {
      "description": "What proving the faces built with Certify Geometry off gave, over every body of the design.",
      "properties": {
        "bodies": {
          "description": "The bodies that had such faces.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "checked": {
          "description": "Faces proved within looser bounds than they were built with.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "not_proved": {
          "description": "Each body with a face not proved, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "proved": {
          "description": "Faces proved within the bounds they were built with.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unchecked": {
          "description": "Faces not proved: kept as built, still unchecked.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "bodies",
        "proved",
        "checked",
        "unchecked"
      ],
      "type": "object"
    },
    "ValidationMode": {
      "description": "When SMLib's full check runs while features are computed.",
      "oneOf": [
        {
          "const": "each_step",
          "description": "After every sweep, boolean and blend inside a feature: a step whose result fails the\ncheck fails the feature there.",
          "type": "string"
        },
        {
          "const": "each_feature",
          "description": "Once per feature (the default): each body the feature makes or changes is checked before\nit is kept, and a body the check refuses fails the feature with the check's reason.",
          "type": "string"
        },
        {
          "const": "off",
          "description": "Never (experimental): a body the check would refuse is kept.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The reply of `diagnostics.validation`.",
  "properties": {
    "crossings": {
      "description": "With `prove`: each body two of whose faces cross (an edge runs through the inside of a\nface), the first such edge found in each.",
      "items": {
        "$ref": "#/$defs/BodyCrossing"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mode": {
      "$ref": "#/$defs/ValidationMode",
      "description": "The mode features are computed under now."
    },
    "previous": {
      "$ref": "#/$defs/ValidationMode",
      "description": "The mode before this call."
    },
    "proved": {
      "anyOf": [
        {
          "$ref": "#/$defs/FacesProved"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `prove`: what proving the faces built with Certify Geometry off gave."
    }
  },
  "required": [
    "mode",
    "previous"
  ],
  "title": "ValidationReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
mode?: each_step | each_feature | off (default: leave it). When the kernel's full check runs on the features computed from now on: after every sweep, boolean and blend (each_step), once on the bodies each feature makes or changes (each_feature, the default; a body it refuses still fails its feature, with the check's reason), or never (off, experimental). Results already there stand until their features are computed again (timeline.compute_all). The app's preference of the same name sets it. prove?: bool (default false: check the bodies now, proving the faces built with Certify Geometry off first, and finding bodies two of whose faces cross: an edge that runs through the inside of a face). Returns {mode, previous, proved?: {bodies, proved, checked, unchecked, not_proved}, crossings?: [{body, edge, face, at}]}
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bug_report",
  "id": "diagnostics.validation",
  "label": "Validation",
  "panel": "",
  "params": "mode?: each_step | each_feature | off (default: leave it). When the kernel's full check runs on the features computed from now on: after every sweep, boolean and blend (each_step), once on the bodies each feature makes or changes (each_feature, the default; a body it refuses still fails its feature, with the check's reason), or never (off, experimental). Results already there stand until their features are computed again (timeline.compute_all). The app's preference of the same name sets it. prove?: bool (default false: check the bodies now, proving the faces built with Certify Geometry off first, and finding bodies two of whose faces cross: an edge that runs through the inside of a face). Returns {mode, previous, proved?: {bodies, proved, checked, unchecked, not_proved}, crossings?: [{body, edge, face, at}]}",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
