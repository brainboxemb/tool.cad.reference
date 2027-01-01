{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.inspect.json)

## Input JSON Schema

Describe a timeline folder (\`group\`), a feature (\`feature\`), or several features at one state of the design (\`features\`): a feature's definition, the fields \`timeline.edit\` changes with their values, and its named inputs. Nothing is changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | A feature, by id or name. Without \`group\` or \`features\`, needed; \`null\` is refused. |  |
| ` features ` | [` InspectFeatures `](#input-json-schema-type-inspectfeatures) | No | Several features, read at one state of the design: \`"all"\`, or a list of up to 10000 feature ids. Only without \`feature\` and \`group\`; \`null\` is refused. The reply then gives the design's \`document\_id\` and \`revision\` (as \`document.revision\`), each feature with its \`component\`, and the ids that name no feature in \`missing\`. |  |
| ` group ` | [` FolderId `](#input-json-schema-type-folderid) | No | A timeline folder, by id. When the key is given (\`null\` too, which is refused), \`feature\` is ignored. |  |


### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type FolderId

` integer `

A timeline folder, by id. minimum: ` 0 `


#### Input JSON Schema type InspectFeatures

` string ` \| ` array ` of (` integer `)

"all" for every feature in timeline order, or a list of feature ids (whole numbers, not names: a name is looked up in the active component).

- ` anyOf 1 ` — ` string `: enum: ` ["all"] `
- ` anyOf 2 ` — ` array ` of (` integer `): maxItems: ` 10000 `
    - ` Array item ` — ` integer `: minimum: ` 0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    },
    "FolderId": {
      "description": "A timeline folder, by id.",
      "minimum": 0,
      "type": "integer"
    },
    "InspectFeatures": {
      "anyOf": [
        {
          "enum": [
            "all"
          ],
          "type": "string"
        },
        {
          "items": {
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "\"all\" for every feature in timeline order, or a list of feature ids (whole numbers, not names: a name is looked up in the active component)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "group"
      ]
    },
    {
      "required": [
        "feature"
      ]
    },
    {
      "required": [
        "features"
      ]
    }
  ],
  "description": "Describe a timeline folder (`group`), a feature (`feature`), or several features at one state\nof the design (`features`): a feature's definition, the fields `timeline.edit` changes with\ntheir values, and its named inputs. Nothing is changed.",
  "not": {
    "anyOf": [
      {
        "required": [
          "features",
          "feature"
        ]
      },
      {
        "required": [
          "features",
          "group"
        ]
      }
    ]
  },
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "A feature, by id or name. Without `group` or `features`, needed; `null` is refused."
    },
    "features": {
      "$ref": "#/$defs/InspectFeatures",
      "description": "Several features, read at one state of the design: `\"all\"`, or a list of up to 10000\nfeature ids. Only without `feature` and `group`; `null` is refused. The reply then gives\nthe design's `document_id` and `revision` (as `document.revision`), each feature with its\n`component`, and the ids that name no feature in `missing`."
    },
    "group": {
      "$ref": "#/$defs/FolderId",
      "description": "A timeline folder, by id. When the key is given (`null` too, which is refused),\n`feature` is ignored."
    }
  },
  "title": "TimelineInspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.inspect\` returns: a folder, a feature, or several features.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ErrorCodeReply

` object `

A failed kernel call's stable code: equal for two failures of one kind at one place in the kernel, whatever the design, its numbers or its names, so failures are grouped by it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` call ` | ` string ` | Yes | The kernel call that failed, such as \`blend\`. |  |
| ` class ` | ` string ` | Yes | The kernel's class of the error: \`refusal\` (a fact of the geometry: change the input), \`defect\` (the kernel's fault), \`port\_failure\` (a part of the kernel not ported, or a preparation it needs), or \`unclassed\` (none of them, and every failure of kind 0). |  |
| ` kind ` | ` integer ` | Yes | The kernel's number for the kind of failure, never reused; 0 for one the kernel's operations library decided itself. | minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" ` |
| ` operation ` | ` string ` | Yes | The kernel routine that failed (a module path), or for kind 0 the library's name of the error. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureInfo

` object `

A feature as \`timeline.inspect\` describes it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` definition ` | ` object ` | Yes | The fields \`timeline.edit\`'s \`set\` changes, with their values now. A fillet's and a chamfer's always give \`tangent\_chain\`. |  |
| ` design_units ` | ` string ` | Yes | The units of the design. A length in \`definition\` or \`inputs\` that is arithmetic without a unit, such as \`1/4\`, is read in them. \`timeline.add\` takes it, so the length stays the same in a design with other units. |  |
| ` error ` | ` string \| null ` | Yes | Why the feature fails to build; null when it doesn't. |  |
| ` id ` | ` integer ` | Yes | The feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` inputs ` | ` array ` of ([` FeatureInput `](#output-json-schema-type-featureinput)) | Yes | The named inputs \`parameters.change\` can also set. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` omitted ` | ` array ` of ([` OmittedField `](#output-json-schema-type-omittedfield)) | Yes | Fields left out of \`definition\` for their size, with what each holds. |  |
| ` rolled_back ` | ` boolean ` | Yes | Whether the feature is after the history marker, so it is not built. |  |
| ` suppressed ` | ` boolean ` | Yes |  |  |
| ` type ` | ` string ` | Yes | The feature's type key (as the command that made it names it). |  |
| ` type_name ` | ` string ` | Yes | The type, in words. |  |
| ` warning ` | ` string \| null ` | Yes | A warning the feature built with; null when there is none. |  |
| ` changed_bodies ` | ` array \| null ` | No | The bodies there before the feature whose geometry the feature changed. Left out as \`created\_bodies\` is. |  |
| ` created_bodies ` | ` array \| null ` | No | The bodies the feature made, from the model just before it and just after it. Left out when the feature is rolled back, suppressed or fails, so it built nothing. |  |
| ` error_code ` | [` ErrorCodeReply `](#output-json-schema-type-errorcodereply) \| ` null ` | No | The stable code of the kernel call it fails with; present only when it fails with one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message when a hole's start moved to the first face. |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | That a join kept pieces that only touch as separate bodies, with the edit that makes them one body, as the reply of a new feature says it. Absent when it kept none. |  |
| ` pick_names ` | [` PickNames `](#output-json-schema-type-picknames) \| ` null ` | No | The names the feature follows its picked edges and faces by; left out when it stores none. |  |
| ` position_now ` | ` array \| null ` | No | For a hole placed by length expressions (\`at\`) or at one sketch point: where they place it now, as the hole is drilled from it, in the frame of \`definition.position\`, which keeps the point the hole was given when it was made. Left out for any other feature. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` removed_bodies ` | ` array \| null ` | No | The bodies there before the feature and gone after it (a Combine's tools). Left out as \`created\_bodies\` is. |  |
| ` report ` | ` object ` | No | What the last build of the feature counted, for features that keep a report (Living Hinge: the fields of its create reply, slots to band\_width\_mm); absent for the others. |  |


#### Output JSON Schema type FeatureInput

` object `

One input of a feature.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expression ` | ` string ` | Yes | Its expression. |  |
| ` label ` | ` string ` | Yes | What the input is, in words. |  |
| ` param ` | ` string \| null ` | Yes | The parameter it is bound to; null when none. |  |
| ` unit ` | ` string ` | Yes | The unit its number is read in. Length arithmetic without a unit is read in \`design\_units\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ListedFeature

` object `

A feature in \`timeline.inspect\`'s reply for \`features\`: what it gives for that one feature, and the feature's component.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component the feature belongs to, by id; 0 for the root. | minimum: ` 0 `; format: ` "uint64" ` |
| ` definition ` | ` object ` | Yes | The fields \`timeline.edit\`'s \`set\` changes, with their values now. A fillet's and a chamfer's always give \`tangent\_chain\`. |  |
| ` design_units ` | ` string ` | Yes | The units of the design. A length in \`definition\` or \`inputs\` that is arithmetic without a unit, such as \`1/4\`, is read in them. \`timeline.add\` takes it, so the length stays the same in a design with other units. |  |
| ` error ` | ` string \| null ` | Yes | Why the feature fails to build; null when it doesn't. |  |
| ` id ` | ` integer ` | Yes | The feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` inputs ` | ` array ` of ([` FeatureInput `](#output-json-schema-type-featureinput)) | Yes | The named inputs \`parameters.change\` can also set. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` omitted ` | ` array ` of ([` OmittedField `](#output-json-schema-type-omittedfield)) | Yes | Fields left out of \`definition\` for their size, with what each holds. |  |
| ` rolled_back ` | ` boolean ` | Yes | Whether the feature is after the history marker, so it is not built. |  |
| ` suppressed ` | ` boolean ` | Yes |  |  |
| ` type ` | ` string ` | Yes | The feature's type key (as the command that made it names it). |  |
| ` type_name ` | ` string ` | Yes | The type, in words. |  |
| ` warning ` | ` string \| null ` | Yes | A warning the feature built with; null when there is none. |  |
| ` changed_bodies ` | ` array \| null ` | No | The bodies there before the feature whose geometry the feature changed. Left out as \`created\_bodies\` is. |  |
| ` created_bodies ` | ` array \| null ` | No | The bodies the feature made, from the model just before it and just after it. Left out when the feature is rolled back, suppressed or fails, so it built nothing. |  |
| ` error_code ` | [` ErrorCodeReply `](#output-json-schema-type-errorcodereply) \| ` null ` | No | The stable code of the kernel call it fails with; present only when it fails with one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message when a hole's start moved to the first face. |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | That a join kept pieces that only touch as separate bodies, with the edit that makes them one body, as the reply of a new feature says it. Absent when it kept none. |  |
| ` pick_names ` | [` PickNames `](#output-json-schema-type-picknames) \| ` null ` | No | The names the feature follows its picked edges and faces by; left out when it stores none. |  |
| ` position_now ` | ` array \| null ` | No | For a hole placed by length expressions (\`at\`) or at one sketch point: where they place it now, as the hole is drilled from it, in the frame of \`definition.position\`, which keeps the point the hole was given when it was made. Left out for any other feature. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` removed_bodies ` | ` array \| null ` | No | The bodies there before the feature and gone after it (a Combine's tools). Left out as \`created\_bodies\` is. |  |
| ` report ` | ` object ` | No | What the last build of the feature counted, for features that keep a report (Living Hinge: the fields of its create reply, slots to band\_width\_mm); absent for the others. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OmittedField

` object `

A field \`timeline.inspect\` left out of a definition.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` field ` | ` string ` | Yes | The field's name. |  |
| ` what ` | ` string ` | Yes | What it holds. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PickNames

` object `

The names a feature follows its picks by, as the design file stores them and \`timeline.export\_script\` writes them. \`timeline.edit\` does not change them: it works them out again from the picks. A key is left out when the feature stores none of that kind.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edge_names ` | ` array ` of (` string `) | No | The persistent names of the picked edges, in the order of the picks. |  |
| ` edge_refs ` | ` array ` of (` object `) | No | Where each picked edge sat in its body when it was picked. |  |
| ` face_names ` | ` array ` of (` string `) | No | The persistent names of the faces at the feature's face points, in their order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ErrorCodeReply": {
      "description": "A failed kernel call's stable code: equal for two failures of one kind at one place in the\nkernel, whatever the design, its numbers or its names, so failures are grouped by it.",
      "properties": {
        "call": {
          "description": "The kernel call that failed, such as `blend`.",
          "type": "string"
        },
        "class": {
          "description": "The kernel's class of the error: `refusal` (a fact of the geometry: change the input),\n`defect` (the kernel's fault), `port_failure` (a part of the kernel not ported, or a\npreparation it needs), or `unclassed` (none of them, and every failure of kind 0).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "The kernel's number for the kind of failure, never reused; 0 for one the kernel's\noperations library decided itself.",
          "format": "uint16",
          "maximum": 65535,
          "minimum": 0,
          "type": "integer"
        },
        "operation": {
          "description": "The kernel routine that failed (a module path), or for kind 0 the library's name of the\nerror.",
          "type": "string"
        }
      },
      "required": [
        "call",
        "kind",
        "operation",
        "class"
      ],
      "type": "object"
    },
    "FeatureInfo": {
      "description": "A feature as `timeline.inspect` describes it.",
      "properties": {
        "changed_bodies": {
          "description": "The bodies there before the feature whose geometry the feature changed. Left out as\n`created_bodies` is.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "created_bodies": {
          "description": "The bodies the feature made, from the model just before it and just after it. Left out\nwhen the feature is rolled back, suppressed or fails, so it built nothing.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "definition": {
          "description": "The fields `timeline.edit`'s `set` changes, with their values now. A fillet's and a\nchamfer's always give `tangent_chain`.",
          "type": "object"
        },
        "design_units": {
          "description": "The units of the design. A length in `definition` or `inputs` that is arithmetic without a unit,\nsuch as `1/4`, is read in them. `timeline.add` takes it, so the length stays the same in a design\nwith other units.",
          "type": "string"
        },
        "error": {
          "description": "Why the feature fails to build; null when it doesn't.",
          "type": [
            "string",
            "null"
          ]
        },
        "error_code": {
          "anyOf": [
            {
              "$ref": "#/$defs/ErrorCodeReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "The stable code of the kernel call it fails with; present only when it fails with one."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "inputs": {
          "description": "The named inputs `parameters.change` can also set.",
          "items": {
            "$ref": "#/$defs/FeatureInput"
          },
          "type": "array"
        },
        "name": {
          "type": "string"
        },
        "note": {
          "description": "An informational message when a hole's start moved to the first face.",
          "type": [
            "string",
            "null"
          ]
        },
        "notice": {
          "anyOf": [
            {
              "$ref": "#/$defs/FeatureNotice"
            },
            {
              "type": "null"
            }
          ],
          "description": "That a join kept pieces that only touch as separate bodies, with the edit that makes them\none body, as the reply of a new feature says it. Absent when it kept none."
        },
        "omitted": {
          "description": "Fields left out of `definition` for their size, with what each holds.",
          "items": {
            "$ref": "#/$defs/OmittedField"
          },
          "type": "array"
        },
        "pick_names": {
          "anyOf": [
            {
              "$ref": "#/$defs/PickNames"
            },
            {
              "type": "null"
            }
          ],
          "description": "The names the feature follows its picked edges and faces by; left out when it stores none."
        },
        "position_now": {
          "description": "For a hole placed by length expressions (`at`) or at one sketch point: where they place it\nnow, as the hole is drilled from it, in the frame of `definition.position`, which keeps\nthe point the hole was given when it was made. Left out for any other feature.",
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
        "removed_bodies": {
          "description": "The bodies there before the feature and gone after it (a Combine's tools). Left out as\n`created_bodies` is.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "report": {
          "description": "What the last build of the feature counted, for features that keep a report (Living\nHinge: the fields of its create reply, slots to band_width_mm); absent for the others.",
          "type": "object"
        },
        "rolled_back": {
          "description": "Whether the feature is after the history marker, so it is not built.",
          "type": "boolean"
        },
        "suppressed": {
          "type": "boolean"
        },
        "type": {
          "description": "The feature's type key (as the command that made it names it).",
          "type": "string"
        },
        "type_name": {
          "description": "The type, in words.",
          "type": "string"
        },
        "warning": {
          "description": "A warning the feature built with; null when there is none.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "type",
        "type_name",
        "suppressed",
        "rolled_back",
        "design_units",
        "definition",
        "omitted",
        "inputs",
        "error",
        "warning"
      ],
      "type": "object"
    },
    "FeatureInput": {
      "description": "One input of a feature.",
      "properties": {
        "expression": {
          "description": "Its expression.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "What the input is, in words.",
          "type": "string"
        },
        "param": {
          "description": "The parameter it is bound to; null when none.",
          "type": [
            "string",
            "null"
          ]
        },
        "unit": {
          "description": "The unit its number is read in. Length arithmetic without a unit is read in `design_units`.",
          "type": "string"
        }
      },
      "required": [
        "label",
        "param",
        "expression",
        "unit"
      ],
      "type": "object"
    },
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The text to show.",
          "type": "string"
        }
      },
      "required": [
        "message",
        "contact",
        "action"
      ],
      "type": "object"
    },
    "ListedFeature": {
      "description": "A feature in `timeline.inspect`'s reply for `features`: what it gives for that one feature,\nand the feature's component.",
      "properties": {
        "changed_bodies": {
          "description": "The bodies there before the feature whose geometry the feature changed. Left out as\n`created_bodies` is.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "component": {
          "description": "The component the feature belongs to, by id; 0 for the root.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "created_bodies": {
          "description": "The bodies the feature made, from the model just before it and just after it. Left out\nwhen the feature is rolled back, suppressed or fails, so it built nothing.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "definition": {
          "description": "The fields `timeline.edit`'s `set` changes, with their values now. A fillet's and a\nchamfer's always give `tangent_chain`.",
          "type": "object"
        },
        "design_units": {
          "description": "The units of the design. A length in `definition` or `inputs` that is arithmetic without a unit,\nsuch as `1/4`, is read in them. `timeline.add` takes it, so the length stays the same in a design\nwith other units.",
          "type": "string"
        },
        "error": {
          "description": "Why the feature fails to build; null when it doesn't.",
          "type": [
            "string",
            "null"
          ]
        },
        "error_code": {
          "anyOf": [
            {
              "$ref": "#/$defs/ErrorCodeReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "The stable code of the kernel call it fails with; present only when it fails with one."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "inputs": {
          "description": "The named inputs `parameters.change` can also set.",
          "items": {
            "$ref": "#/$defs/FeatureInput"
          },
          "type": "array"
        },
        "name": {
          "type": "string"
        },
        "note": {
          "description": "An informational message when a hole's start moved to the first face.",
          "type": [
            "string",
            "null"
          ]
        },
        "notice": {
          "anyOf": [
            {
              "$ref": "#/$defs/FeatureNotice"
            },
            {
              "type": "null"
            }
          ],
          "description": "That a join kept pieces that only touch as separate bodies, with the edit that makes them\none body, as the reply of a new feature says it. Absent when it kept none."
        },
        "omitted": {
          "description": "Fields left out of `definition` for their size, with what each holds.",
          "items": {
            "$ref": "#/$defs/OmittedField"
          },
          "type": "array"
        },
        "pick_names": {
          "anyOf": [
            {
              "$ref": "#/$defs/PickNames"
            },
            {
              "type": "null"
            }
          ],
          "description": "The names the feature follows its picked edges and faces by; left out when it stores none."
        },
        "position_now": {
          "description": "For a hole placed by length expressions (`at`) or at one sketch point: where they place it\nnow, as the hole is drilled from it, in the frame of `definition.position`, which keeps\nthe point the hole was given when it was made. Left out for any other feature.",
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
        "removed_bodies": {
          "description": "The bodies there before the feature and gone after it (a Combine's tools). Left out as\n`created_bodies` is.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "report": {
          "description": "What the last build of the feature counted, for features that keep a report (Living\nHinge: the fields of its create reply, slots to band_width_mm); absent for the others.",
          "type": "object"
        },
        "rolled_back": {
          "description": "Whether the feature is after the history marker, so it is not built.",
          "type": "boolean"
        },
        "suppressed": {
          "type": "boolean"
        },
        "type": {
          "description": "The feature's type key (as the command that made it names it).",
          "type": "string"
        },
        "type_name": {
          "description": "The type, in words.",
          "type": "string"
        },
        "warning": {
          "description": "A warning the feature built with; null when there is none.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "type",
        "type_name",
        "suppressed",
        "rolled_back",
        "design_units",
        "definition",
        "omitted",
        "inputs",
        "error",
        "warning",
        "component"
      ],
      "type": "object"
    },
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "The action's label.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "label",
        "command",
        "params"
      ],
      "type": "object"
    },
    "OmittedField": {
      "description": "A field `timeline.inspect` left out of a definition.",
      "properties": {
        "field": {
          "description": "The field's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "what": {
          "description": "What it holds.",
          "type": "string"
        }
      },
      "required": [
        "field",
        "what"
      ],
      "type": "object"
    },
    "PickNames": {
      "description": "The names a feature follows its picks by, as the design file stores them and\n`timeline.export_script` writes them. `timeline.edit` does not change them: it works them out\nagain from the picks. A key is left out when the feature stores none of that kind.",
      "properties": {
        "edge_names": {
          "description": "The persistent names of the picked edges, in the order of the picks.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "edge_refs": {
          "description": "Where each picked edge sat in its body when it was picked.",
          "items": {
            "description": "The edge's direction (zero for a curved edge), and the corners of its body's bounding box then.",
            "properties": {
              "dir": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "max": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "min": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              }
            },
            "required": [
              "dir",
              "min",
              "max"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "face_names": {
          "description": "The persistent names of the faces at the feature's face points, in their order.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "A timeline folder, for `group`.",
      "properties": {
        "features": {
          "description": "Its features, by id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "group": {
          "description": "The folder, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "Its joints, by id.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        },
        "parent": {
          "description": "The folder that holds it; null at the timeline root.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "group",
        "name",
        "parent",
        "features",
        "joints"
      ],
      "type": "object"
    },
    {
      "$ref": "#/$defs/FeatureInfo",
      "description": "A feature, for `feature`."
    },
    {
      "description": "Several features, for `features`, all read at one state of the design.",
      "properties": {
        "document_id": {
          "description": "The open design's identity, as `document.revision` gives it.",
          "type": "string"
        },
        "features": {
          "description": "The features, in the order asked for (timeline order for `\"all\"`), without repeats.",
          "items": {
            "$ref": "#/$defs/ListedFeature"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "missing": {
          "description": "The ids asked for that name no feature, in the order given, without repeats.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "revision": {
          "description": "The state of the design the features were read at, as `document.revision` gives it.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "document_id",
        "revision",
        "features",
        "missing"
      ],
      "type": "object"
    }
  ],
  "description": "What `timeline.inspect` returns: a folder, a feature, or several features.",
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
    }
  },
  "title": "TimelineInspectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
group: folder id → group, name, parent, features, joints; or feature: id|name → type, design_units (the design's units: arithmetic without a unit, 1/4, is read in them), definition (the fields timeline.edit's set changes, with their current values; a fillet's and a chamfer's always give tangent_chain), position_now?: [x,y,z] (a hole placed by expressions or at one sketch point: where they place it now; definition's position keeps the point it was made at), pick_names?: {edge_names?, edge_refs?, face_names?} (the names the feature follows its picked edges and faces by, as the design file stores them and timeline.export_script writes them; left out when it stores none), inputs: [{label, param, expression, unit}] (named inputs parameters.change can also set), error, warning, notice?: {message, contact, action} (a join kept pieces that only touch as separate bodies: why, and the command that makes them one body), report? (what the last build counted, for features that keep it: Living Hinge's slots to band_width_mm), created_bodies?, changed_bodies?, removed_bodies? (the bodies the feature made, changed and removed, from the model just before and just after it; left out when the feature is rolled back, suppressed or fails); or features: "all" (every feature, in timeline order) or [ids] (up to 10000; ids only, not names), without feature and group → document_id, revision (both as document.revision gives them, read in the same call), features: [what feature gives for each, plus component: its component's id, 0 for the root], missing: [the ids that name no feature]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "timeline.inspect",
  "label": "Inspect Feature",
  "panel": "",
  "params": "group: folder id → group, name, parent, features, joints; or feature: id|name → type, design_units (the design's units: arithmetic without a unit, 1/4, is read in them), definition (the fields timeline.edit's set changes, with their current values; a fillet's and a chamfer's always give tangent_chain), position_now?: [x,y,z] (a hole placed by expressions or at one sketch point: where they place it now; definition's position keeps the point it was made at), pick_names?: {edge_names?, edge_refs?, face_names?} (the names the feature follows its picked edges and faces by, as the design file stores them and timeline.export_script writes them; left out when it stores none), inputs: [{label, param, expression, unit}] (named inputs parameters.change can also set), error, warning, notice?: {message, contact, action} (a join kept pieces that only touch as separate bodies: why, and the command that makes them one body), report? (what the last build counted, for features that keep it: Living Hinge's slots to band_width_mm), created_bodies?, changed_bodies?, removed_bodies? (the bodies the feature made, changed and removed, from the model just before and just after it; left out when the feature is rolled back, suppressed or fails); or features: \"all\" (every feature, in timeline order) or [ids] (up to 10000; ids only, not names), without feature and group → document_id, revision (both as document.revision gives them, read in the same call), features: [what feature gives for each, plus component: its component's id, 0 for the root], missing: [the ids that name no feature]",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
