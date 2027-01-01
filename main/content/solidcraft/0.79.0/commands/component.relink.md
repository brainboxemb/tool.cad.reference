{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.relink",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.relink.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.relink.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.relink.json)

## Input JSON Schema

Replace the source of a linked component with another saved design, for all its occurrences, keeping their identities and placements, or with \`occurrence\` for that one only. The design is read and checked before anything changes; one undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The linked component, by id or name. |  |
| ` path ` | ` string ` | Yes | The saved design to link instead, \`.sc\` or \`.json\`. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` configuration ` | [` RowRef `](#input-json-schema-type-rowref) \| ` null ` | No | Source configuration row, by name or stable id. Omitted preserves the selection for the same source file; a different file follows its saved state. Null clears the selection. |  |
| ` configuration_identity ` | ` integer \| null ` | No | The selected row's expected creation identity, or null for a legacy row. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` flexible ` | ` boolean \| null ` | No | Whether its occurrences are flexible (see \`component.insert\_design\`). Default: each as it is. | default: ` null ` |
| ` names ` | [` RelinkNames `](#input-json-schema-type-relinknames) \| ` null ` | No | \`keep\` (the default) leaves the body names as relinking always did (replaced only when the new source has another number of bodies); \`sync\` takes the new source's body names, also in the materials, appearances and features that name those bodies, and gives the linked feature the source design's name when it still has its component's. The component's own name stays yours. Not used when \`occurrence\` relinks one of several placements: that placement then shows a component made from the new source. |  |
| ` occurrence ` | ` integer ` | No | One of its placements, by id. When the component has other placements, only this one comes to show the design, as a placement of the component already linked to it or of a new one under the same parent, keeping its position, grounding and joints. | minimum: ` 0 `; format: ` "uint64" ` |
| ` parameters ` | ` object \| null ` | No | Values to build the design with, as \`component.insert\_design\` takes them. Omitted keeps the link's for the same source file; null clears them. |  |
| ` structure ` | ` boolean \| null ` | No | Whether the link keeps the design's own components as components inside the linked one (see \`component.insert\_design\`). Default: as the link is. | default: ` null ` |


### Structure: ` configuration `

- ` anyOf 1 ` — [` RowRef `](#input-json-schema-type-rowref)
- ` anyOf 2 ` — ` null `

### Structure: ` names `

- ` anyOf 1 ` — [` RelinkNames `](#input-json-schema-type-relinknames)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type RelinkNames

` string `

Which names \`component.relink\` leaves on the linked bodies: \`keep\` (the names they have) or \`sync\` (the new source's names). The variants carry no docs of their own, so the schema is a plain \`enum\` of the two strings. enum: ` ["keep", "sync"] `


#### Input JSON Schema type RowRef

` string ` \| ` integer `

A configuration row: its name, or its id as \`config.table\` lists it.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "RelinkNames": {
      "description": "Which names `component.relink` leaves on the linked bodies: `keep` (the names they have) or\n`sync` (the new source's names). The variants carry no docs of their own, so the schema is a\nplain `enum` of the two strings.",
      "enum": [
        "keep",
        "sync"
      ],
      "type": "string"
    },
    "RowRef": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A configuration row: its name, or its id as `config.table` lists it."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "anyOf": [
        {
          "not": {
            "required": [
              "configuration_identity"
            ]
          }
        },
        {
          "properties": {
            "configuration": {
              "not": {
                "type": "null"
              }
            }
          },
          "required": [
            "configuration"
          ]
        }
      ]
    }
  ],
  "description": "Replace the source of a linked component with another saved design, for all its occurrences,\nkeeping their identities and placements, or with `occurrence` for that one only. The design is\nread and checked before anything changes; one undo step.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The linked component, by id or name."
    },
    "configuration": {
      "anyOf": [
        {
          "$ref": "#/$defs/RowRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "Source configuration row, by name or stable id. Omitted preserves the selection for\nthe same source file; a different file follows its saved state. Null clears the selection."
    },
    "configuration_identity": {
      "default": null,
      "description": "The selected row's expected creation identity, or null for a legacy row.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "flexible": {
      "default": null,
      "description": "Whether its occurrences are flexible (see `component.insert_design`). Default: each as\nit is.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "names": {
      "anyOf": [
        {
          "$ref": "#/$defs/RelinkNames"
        },
        {
          "type": "null"
        }
      ],
      "description": "`keep` (the default) leaves the body names as relinking always did (replaced only when\nthe new source has another number of bodies); `sync` takes the new source's body names,\nalso in the materials, appearances and features that name those bodies, and gives the\nlinked feature the source design's name when it still has its component's. The\ncomponent's own name stays yours. Not used when `occurrence` relinks one of several\nplacements: that placement then shows a component made from the new source."
    },
    "occurrence": {
      "description": "One of its placements, by id. When the component has other placements, only this one\ncomes to show the design, as a placement of the component already linked to it or of a\nnew one under the same parent, keeping its position, grounding and joints.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "parameters": {
      "additionalProperties": true,
      "description": "Values to build the design with, as `component.insert_design` takes them. Omitted keeps\nthe link's for the same source file; null clears them.",
      "type": [
        "object",
        "null"
      ]
    },
    "path": {
      "description": "The saved design to link instead, `.sc` or `.json`.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "structure": {
      "default": null,
      "description": "Whether the link keeps the design's own components as components inside the linked one\n(see `component.insert_design`). Default: as the link is.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "component",
    "path"
  ],
  "title": "RelinkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.relink\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id: with \`occurrence\`, the one that placement shows now. | minimum: ` 0 `; format: ` "uint64" ` |
| ` feature ` | ` integer ` | Yes | The Import feature that holds the linked bodies, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` geometry_changed ` | ` boolean ` | Yes | Whether the linked bodies are not the ones the link had. |  |
| ` joint_conflicts ` | ` array ` of ([` JointDiagnostic `](#output-json-schema-type-jointdiagnostic)) | Yes | Joints that conflict with others. |  |
| ` joint_deviations ` | ` array ` of ([` JointDeviation `](#output-json-schema-type-jointdeviation)) | Yes | Joints on the relinked component whose resolved origin shifted or rotated. |  |
| ` joint_errors ` | ` array ` of ([` JointDiagnostic `](#output-json-schema-type-jointdiagnostic)) | Yes | Joints that no longer solve, or whose resolved face became incompatible after the relink. |  |
| ` moved_occurrences ` | ` array ` of ([` MovedOccurrence `](#output-json-schema-type-movedoccurrence)) | Yes | Occurrences whose solved world pose moved after the relink. |  |
| ` path ` | ` string ` | Yes | The new file, as the link stores it. |  |
| ` previous_path ` | ` string ` | Yes | The file the link had. |  |
| ` removed_joints ` | ` array ` of ([` JointDiagnostic `](#output-json-schema-type-jointdiagnostic)) | Yes | Joints the relink removed (their part is gone, or the linked design no longer has them), with why. |  |
| ` removed_motion_links ` | ` array ` of ([` RemovedMotionLink `](#output-json-schema-type-removedmotionlink)) | Yes | Motion links (couplings between two joints) the relink removed, with why. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the new design gave that did not come in, and joints to check. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` occurrence ` | ` integer \| null ` | No | With \`occurrence\`: the placement, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` previous_component ` | ` integer \| null ` | No | With \`occurrence\`: the component the placement showed before, by id. | minimum: ` 0 `; format: ` "uint64" ` |


### Structure: ` joint_conflicts `

- ` Array item ` — [` JointDiagnostic `](#output-json-schema-type-jointdiagnostic)

### Structure: ` joint_deviations `

- ` Array item ` — [` JointDeviation `](#output-json-schema-type-jointdeviation)

### Structure: ` joint_errors `

- ` Array item ` — [` JointDiagnostic `](#output-json-schema-type-jointdiagnostic)

### Structure: ` moved_occurrences `

- ` Array item ` — [` MovedOccurrence `](#output-json-schema-type-movedoccurrence)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` removed_joints `

- ` Array item ` — [` JointDiagnostic `](#output-json-schema-type-jointdiagnostic)

### Structure: ` removed_motion_links `

- ` Array item ` — [` RemovedMotionLink `](#output-json-schema-type-removedmotionlink)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type JointDeviation

` object `

A joint origin whose resolved face or frame moved or rotated after a relink.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` incompatible ` | ` boolean ` | Yes | Whether the resolved normal/axis rotated sharply (\>= 45°), indicating a likely re-binding to a different face. |  |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` normal_angle_deg ` | ` number ` | Yes | Angle in degrees between the resolved frame's Z axis (face normal or round axis) before and after. | format: ` "double" ` |
| ` origin_shift_mm ` | ` number ` | Yes | Distance in mm between the resolved origin before and after the relink. | format: ` "double" ` |
| ` side ` | ` string ` | Yes | Which side of the joint deviated (\`"a"\` or \`"b"\`). |  |
| ` face ` | ` string \| null ` | No | Persistent face name on that side, when the origin references a named face. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointDiagnostic

` object `

A joint the solver reports after a relink.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` why ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MovedOccurrence

` object `

An occurrence whose solved world pose changed as a result of a relink.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` rotation_deg ` | ` number ` | Yes | World-space rotation change of the occurrence frame in degrees. | format: ` "double" ` |
| ` translation_mm ` | ` number ` | Yes | World-space translation shift of the occurrence origin in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RemovedMotionLink

` object `

A motion link a relink removed: the two joints it coupled, by id and name, and the value of each it tied (two links between the same joints tie different values).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` integer ` | Yes | The driving joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` a_name ` | ` string ` | Yes |  |  |
| ` b ` | ` integer ` | Yes | The driven joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` b_name ` | ` string ` | Yes |  |  |
| ` ia ` | ` integer ` | Yes | The driving value's index, as \`joint.list\` gives it for the link. | minimum: ` 0 `; format: ` "uint" ` |
| ` ib ` | ` integer ` | Yes | The driven value's index, as \`joint.list\` gives it for the link. | minimum: ` 0 `; format: ` "uint" ` |
| ` why ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "JointDeviation": {
      "description": "A joint origin whose resolved face or frame moved or rotated after a relink.",
      "properties": {
        "face": {
          "description": "Persistent face name on that side, when the origin references a named face.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "incompatible": {
          "description": "Whether the resolved normal/axis rotated sharply (>= 45°), indicating a likely re-binding\nto a different face.",
          "type": "boolean"
        },
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "normal_angle_deg": {
          "description": "Angle in degrees between the resolved frame's Z axis (face normal or round axis) before and after.",
          "format": "double",
          "type": "number"
        },
        "origin_shift_mm": {
          "description": "Distance in mm between the resolved origin before and after the relink.",
          "format": "double",
          "type": "number"
        },
        "side": {
          "description": "Which side of the joint deviated (`\"a\"` or `\"b\"`).",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "side",
        "origin_shift_mm",
        "normal_angle_deg",
        "incompatible"
      ],
      "type": "object"
    },
    "JointDiagnostic": {
      "description": "A joint the solver reports after a relink.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "why": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "why"
      ],
      "type": "object"
    },
    "MovedOccurrence": {
      "description": "An occurrence whose solved world pose changed as a result of a relink.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "rotation_deg": {
          "description": "World-space rotation change of the occurrence frame in degrees.",
          "format": "double",
          "type": "number"
        },
        "translation_mm": {
          "description": "World-space translation shift of the occurrence origin in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "occurrence",
        "name",
        "translation_mm",
        "rotation_deg"
      ],
      "type": "object"
    },
    "RemovedMotionLink": {
      "description": "A motion link a relink removed: the two joints it coupled, by id and name, and the value of\neach it tied (two links between the same joints tie different values).",
      "properties": {
        "a": {
          "description": "The driving joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "a_name": {
          "type": "string"
        },
        "b": {
          "description": "The driven joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "b_name": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "ia": {
          "description": "The driving value's index, as `joint.list` gives it for the link.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "ib": {
          "description": "The driven value's index, as `joint.list` gives it for the link.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "why": {
          "type": "string"
        }
      },
      "required": [
        "a",
        "ia",
        "a_name",
        "b",
        "ib",
        "b_name",
        "why"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.relink` returns.",
  "properties": {
    "component": {
      "description": "The component, by id: with `occurrence`, the one that placement shows now.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "feature": {
      "description": "The Import feature that holds the linked bodies, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "geometry_changed": {
      "description": "Whether the linked bodies are not the ones the link had.",
      "type": "boolean"
    },
    "joint_conflicts": {
      "description": "Joints that conflict with others.",
      "items": {
        "$ref": "#/$defs/JointDiagnostic"
      },
      "type": "array"
    },
    "joint_deviations": {
      "description": "Joints on the relinked component whose resolved origin shifted or rotated.",
      "items": {
        "$ref": "#/$defs/JointDeviation"
      },
      "type": "array"
    },
    "joint_errors": {
      "description": "Joints that no longer solve, or whose resolved face became incompatible after the relink.",
      "items": {
        "$ref": "#/$defs/JointDiagnostic"
      },
      "type": "array"
    },
    "moved_occurrences": {
      "description": "Occurrences whose solved world pose moved after the relink.",
      "items": {
        "$ref": "#/$defs/MovedOccurrence"
      },
      "type": "array"
    },
    "occurrence": {
      "description": "With `occurrence`: the placement, by id.",
      "format": "uint64",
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
      "description": "The new file, as the link stores it.",
      "type": "string"
    },
    "previous_component": {
      "description": "With `occurrence`: the component the placement showed before, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "previous_path": {
      "description": "The file the link had.",
      "type": "string"
    },
    "removed_joints": {
      "description": "Joints the relink removed (their part is gone, or the linked design no longer has them),\nwith why.",
      "items": {
        "$ref": "#/$defs/JointDiagnostic"
      },
      "type": "array"
    },
    "removed_motion_links": {
      "description": "Motion links (couplings between two joints) the relink removed, with why.",
      "items": {
        "$ref": "#/$defs/RemovedMotionLink"
      },
      "type": "array"
    },
    "warnings": {
      "description": "What the new design gave that did not come in, and joints to check.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "component",
    "feature",
    "path",
    "previous_path",
    "geometry_changed",
    "warnings",
    "joint_errors",
    "joint_conflicts",
    "joint_deviations",
    "moved_occurrences",
    "removed_joints",
    "removed_motion_links"
  ],
  "title": "RelinkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name of a linked component; path: a saved design (.sc or .json); configuration?: row name or id, null to follow the saved source state (omitted: keep the selection for the same file, otherwise follow the new file); parameters?: {name: expression} (omitted: keep the link's for the same file; null clears them) — replaces the source and linked bodies for all its occurrences, preserving identities and placements; names?: "keep" (default) leaves the body names as relinking always did (replaced only when the new source has another number of bodies), "sync" takes the new source's body names, renames what other features, materials and appearances keep under the old names with them, and gives the linked feature the source design's name when it still has its component's (component and placement names stay yours; only for the whole component, a placement relinked on its own shows a component made from the new source); occurrence?: one of its placements — when it has others, only that placement comes to show the design, as a placement of the component already linked to it or of a new one under the same parent, keeping its position and joints (component is then the one it shows, previous_component the one it showed); structure?: bool (default: as the link is; true keeps the design's own components as components inside the linked one, as component.insert_design does, false puts every body into the linked component itself; with occurrence it is for a link made new, one that is there stays as it is); flexible?: bool (default: each occurrence as it is; see component.insert_design; with occurrence: that occurrence, which comes rigid without it, since its joints and its pose were its old design's; a joint of this design that is on an occurrence inside it stays where it is, as a frame on the occurrence, and is named in warnings); returns path, previous_path, warnings, joint_errors, joint_conflicts, joint_deviations, moved_occurrences, removed_joints and removed_motion_links (each joint and motion link the relink removed, with why)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "update",
  "id": "component.relink",
  "label": "Relink Source",
  "panel": "",
  "params": "component: id or name of a linked component; path: a saved design (.sc or .json); configuration?: row name or id, null to follow the saved source state (omitted: keep the selection for the same file, otherwise follow the new file); parameters?: {name: expression} (omitted: keep the link's for the same file; null clears them) — replaces the source and linked bodies for all its occurrences, preserving identities and placements; names?: \"keep\" (default) leaves the body names as relinking always did (replaced only when the new source has another number of bodies), \"sync\" takes the new source's body names, renames what other features, materials and appearances keep under the old names with them, and gives the linked feature the source design's name when it still has its component's (component and placement names stay yours; only for the whole component, a placement relinked on its own shows a component made from the new source); occurrence?: one of its placements — when it has others, only that placement comes to show the design, as a placement of the component already linked to it or of a new one under the same parent, keeping its position and joints (component is then the one it shows, previous_component the one it showed); structure?: bool (default: as the link is; true keeps the design's own components as components inside the linked one, as component.insert_design does, false puts every body into the linked component itself; with occurrence it is for a link made new, one that is there stays as it is); flexible?: bool (default: each occurrence as it is; see component.insert_design; with occurrence: that occurrence, which comes rigid without it, since its joints and its pose were its old design's; a joint of this design that is on an occurrence inside it stays where it is, as a frame on the occurrence, and is named in warnings); returns path, previous_path, warnings, joint_errors, joint_conflicts, joint_deviations, moved_occurrences, removed_joints and removed_motion_links (each joint and motion link the relink removed, with why)",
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
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | metadata changed | output: modified |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | input: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
