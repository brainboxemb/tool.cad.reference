{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.update_references",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.update_references.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.update_references.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.update_references.json)

## Input JSON Schema

Read each reference where its source is now, solve and store the sketch, and rebuild what follows it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` capture ` | ` boolean \| null ` | No | First capture the uncaptured moves of the occurrence placements the references read. Default: false. | default: ` null ` |
| ` files ` | ` boolean \| null ` | No | First update linked designs, one component at a time; a component whose file can't be read keeps its bodies and is reported unavailable. Default: false. | default: ` null ` |
| ` reproject ` | ` boolean \| null ` | No | Also read the frozen projections where their sources are now, once: a stale or partly orphaned one gets its missing and moved edges back, its healthy curves keep their ids and the constraints on them. They stay frozen afterwards. Default: false. | default: ` null ` |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) \| ` null ` | No | The sketch. Default: the sketch being edited, else every sketch with references. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchKey `](#input-json-schema-type-sketchkey)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchKey

` number \| string `

A sketch's feature id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchKey": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read each reference where its source is now, solve and store the sketch, and rebuild what\nfollows it.",
  "properties": {
    "capture": {
      "default": null,
      "description": "First capture the uncaptured moves of the occurrence placements the references read.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "files": {
      "default": null,
      "description": "First update linked designs, one component at a time; a component whose file can't be\nread keeps its bodies and is reported unavailable. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "reproject": {
      "default": null,
      "description": "Also read the frozen projections where their sources are now, once: a stale or partly\norphaned one gets its missing and moved edges back, its healthy curves keep their ids and\nthe constraints on them. They stay frozen afterwards. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchKey"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch. Default: the sketch being edited, else every sketch with references."
    }
  },
  "title": "UpdateReferencesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.update\_references\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` captured ` | ` array ` of (` integer `) | Yes | The occurrences whose moves were captured (with \`capture\`). |  |
| ` failed ` | ` array ` of ([` FailedFeature `](#output-json-schema-type-failedfeature)) | Yes |  |  |
| ` files ` | [` FilesUpdate `](#output-json-schema-type-filesupdate) \| ` null ` | Yes | What updating linked designs did (with \`files\`), else \`null\`. |  |
| ` links ` | ` array ` of ([` LinkUpdate `](#output-json-schema-type-linkupdate)) | Yes |  |  |
| ` ok ` | ` boolean ` | Yes | Nothing failed, no reference is lost and every linked design could be read. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` captured `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` failed `

- ` Array item ` — [` FailedFeature `](#output-json-schema-type-failedfeature)

### Structure: ` files `

- ` anyOf 1 ` — [` FilesUpdate `](#output-json-schema-type-filesupdate)
- ` anyOf 2 ` — ` null `

### Structure: ` links `

- ` Array item ` — [` LinkUpdate `](#output-json-schema-type-linkupdate)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FailedFeature

` object `

A feature after the updated sketches that failed to rebuild.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes |  |  |
| ` feature ` | ` integer ` | Yes | The feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FilesUpdate

` object `

What updating linked designs did.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` unavailable ` | ` array ` of ([` UnavailableFile `](#output-json-schema-type-unavailablefile)) | Yes |  |  |
| ` unchanged ` | ` array ` of (` string `) | Yes | The ones it found unchanged, by name. |  |
| ` updated ` | ` array ` of (` string `) | Yes | The linked components \`component.update\_links\` updated, by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LinkUpdate

` object ` \| ` object `

One entry of what \`sketch.update\_references\` did: a link and how it went, or a sketch's warnings.

- ` anyOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` link ` — ` string ` (required in this object): The link's id.
    - ` sketch ` — ` integer ` (required in this object): The sketch's feature id. minimum: ` 0 `; format: ` "uint64" `
    - ` source ` — ` string ` (required in this object): The source, in words.
    - ` status ` — ` string ` (required in this object): \`changed\`, \`unchanged\`, \`frozen\` or \`lost\`.
- ` anyOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` sketch ` — ` integer ` (required in this object): The sketch's feature id. minimum: ` 0 `; format: ` "uint64" `
    - ` warnings ` — ` array ` of (` string `) (required in this object): What updating its references reported.
        - ` Array item ` — ` string `

#### Output JSON Schema type UnavailableFile

` object `

A linked component whose design file couldn't be read.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FailedFeature": {
      "description": "A feature after the updated sketches that failed to rebuild.",
      "properties": {
        "error": {
          "type": "string"
        },
        "feature": {
          "description": "The feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "feature",
        "name",
        "error"
      ],
      "type": "object"
    },
    "FilesUpdate": {
      "description": "What updating linked designs did.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "unavailable": {
          "items": {
            "$ref": "#/$defs/UnavailableFile"
          },
          "type": "array"
        },
        "unchanged": {
          "description": "The ones it found unchanged, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "updated": {
          "description": "The linked components `component.update_links` updated, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "updated",
        "unchanged",
        "unavailable"
      ],
      "type": "object"
    },
    "LinkUpdate": {
      "anyOf": [
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "link": {
              "description": "The link's id.",
              "type": "string"
            },
            "sketch": {
              "description": "The sketch's feature id.",
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "source": {
              "description": "The source, in words.",
              "type": "string"
            },
            "status": {
              "description": "`changed`, `unchanged`, `frozen` or `lost`.",
              "type": "string"
            }
          },
          "required": [
            "sketch",
            "link",
            "source",
            "status"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "sketch": {
              "description": "The sketch's feature id.",
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "warnings": {
              "description": "What updating its references reported.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "sketch",
            "warnings"
          ],
          "type": "object"
        }
      ],
      "description": "One entry of what `sketch.update_references` did: a link and how it went, or a sketch's\nwarnings."
    },
    "UnavailableFile": {
      "description": "A linked component whose design file couldn't be read.",
      "properties": {
        "component": {
          "description": "The component's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "error": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "component",
        "error"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.update_references` returns.",
  "properties": {
    "captured": {
      "description": "The occurrences whose moves were captured (with `capture`).",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "failed": {
      "items": {
        "$ref": "#/$defs/FailedFeature"
      },
      "type": "array"
    },
    "files": {
      "anyOf": [
        {
          "$ref": "#/$defs/FilesUpdate"
        },
        {
          "type": "null"
        }
      ],
      "description": "What updating linked designs did (with `files`), else `null`."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "links": {
      "items": {
        "$ref": "#/$defs/LinkUpdate"
      },
      "type": "array"
    },
    "ok": {
      "description": "Nothing failed, no reference is lost and every linked design could be read.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "links",
    "captured",
    "files",
    "failed",
    "ok"
  ],
  "title": "UpdateReferencesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch?: id|name (default: every sketch with links); capture?: bool (first capture the uncaptured moves of the placements the links read); files?: bool (first update linked designs, one component at a time: a component whose file cannot be read keeps its bodies and is reported unavailable); reproject?: bool (also read the frozen projections once, where their sources are now: a stale or partly orphaned one gets its missing and moved edges back, its healthy curves keep their ids and the constraints on them; they report changed, unchanged or lost (the source is gone: ok is false) and stay frozen). Reads each link where its source is now, solves and stores the sketch, rebuilds what follows. Reports each link changed, unchanged, frozen or lost, and the features that failed (ok: false)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "update",
  "id": "sketch.update_references",
  "label": "Update References",
  "panel": "",
  "params": "sketch?: id|name (default: every sketch with links); capture?: bool (first capture the uncaptured moves of the placements the links read); files?: bool (first update linked designs, one component at a time: a component whose file cannot be read keeps its bodies and is reported unavailable); reproject?: bool (also read the frozen projections once, where their sources are now: a stale or partly orphaned one gets its missing and moved edges back, its healthy curves keep their ids and the constraints on them; they report changed, unchanged or lost (the source is gone: ok is false) and stay frozen). Reads each link where its source is now, solves and stores the sketch, rebuilds what follows. Reports each link changed, unchanged, frozen or lost, and the features that failed (ok: false)",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.update_references.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.update_references.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.update_references.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.update_references.md) | metadata changed | input: modified |
| [0.52.0](../../0.52.0/commands/sketch.update_references.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.update_references.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
