{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "assembly.constraint.edit",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/assembly.constraint.edit.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/assembly.constraint.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/assembly.constraint.edit.json)

## Input JSON Schema

Change a constraint (a joint made with \`assembly.constraint.create\`) in place: its rule, gap, angle, facing, name or suppression. A new rule must fit the references the constraint has; the gap carries over. The change goes through joint.edit: the values start again where the parts are.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The constraint, by id or name. |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | An angle rule's angle: an angle, or an expression. Needed to change to angle. |  |
| ` flip ` | ` boolean \| null ` | No | True turns b over: from the new rule's way after a type change, else from how it faces now. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The constraint's new name, at most 128 characters once surrounding spaces are cut (the constraint's own name is taken whatever its length). Blank text changes nothing. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The gap: a length, or an expression the constraint follows. Default: the gap it has. |  |
| ` quiet ` | ` boolean \| null ` | No | Leave out the degrees of freedom and the fixed occurrences in the reply. | default: ` null ` |
| ` suppressed ` | ` boolean \| null ` | No | Suppress the constraint (true) or bring it back (false). | default: ` null ` |
| ` type ` | [` ConstraintType `](#input-json-schema-type-constrainttype) \| ` null ` | No | The new rule, as assembly.constraint.create takes it. Default: the rule it has. |  |


### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` type `

- ` anyOf 1 ` — [` ConstraintType `](#input-json-schema-type-constrainttype)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type ConstraintType

` string `

The rule: mate (two planes against each other), flush (two planes facing the same way), distance (a plane or a point \`offset\` from a plane), concentric (two round faces on one axis), insert (two round edges at one centre: only a turn is left), parallel, perpendicular, angle (two planes or axes), tangent (a cylinder resting on a plane), point\_on\_axis, or center (a plane aligned to the midplane of two parallel faces; at least one side needs \`faces\`). Case, spaces, \`\_\` and \`-\` are ignored; coincident, axis and centered are also taken. minLength: ` 1 `


#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
    },
    "ConstraintType": {
      "description": "The rule: mate (two planes against each other), flush (two planes facing the same way), distance (a plane or a point `offset` from a plane), concentric (two round faces on one axis), insert (two round edges at one centre: only a turn is left), parallel, perpendicular, angle (two planes or axes), tangent (a cylinder resting on a plane), point_on_axis, or center (a plane aligned to the midplane of two parallel faces; at least one side needs `faces`). Case, spaces, `_` and `-` are ignored; coincident, axis and centered are also taken.",
      "minLength": 1,
      "type": "string"
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a constraint (a joint made with `assembly.constraint.create`) in place: its rule, gap,\nangle, facing, name or suppression. A new rule must fit the references the constraint has; the gap\ncarries over. The change goes through joint.edit: the values start again where the parts are.",
  "properties": {
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "An angle rule's angle: an angle, or an expression. Needed to change to angle."
    },
    "constraint": {
      "$ref": "#/$defs/IdOrName",
      "description": "The constraint, by id or name."
    },
    "flip": {
      "default": null,
      "description": "True turns b over: from the new rule's way after a type change, else from how it faces now.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The constraint's new name, at most 128 characters once surrounding spaces are cut (the\nconstraint's own name is taken whatever its length). Blank text changes nothing.",
      "type": [
        "string",
        "null"
      ]
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The gap: a length, or an expression the constraint follows. Default: the gap it has."
    },
    "quiet": {
      "default": null,
      "description": "Leave out the degrees of freedom and the fixed occurrences in the reply.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "suppressed": {
      "default": null,
      "description": "Suppress the constraint (true) or bring it back (false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "type": {
      "anyOf": [
        {
          "$ref": "#/$defs/ConstraintType"
        },
        {
          "type": "null"
        }
      ],
      "description": "The new rule, as assembly.constraint.create takes it. Default: the rule it has."
    }
  },
  "required": [
    "constraint"
  ],
  "title": "EditConstraintParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.edit\` returns: the edited joint, the joints that disagree with the solved placement, and those the solve could not apply. Unless \`quiet\`, also each occurrence's degrees of freedom and the occurrences fixed in place.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes |  |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes |  |  |
| ` joint ` | ` integer ` | Yes | The edited joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` dof ` | ` array \| null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` array \| null ` | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` conflicts `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` dof `

- ` Array item ` — [` OccurrenceDof `](#output-json-schema-type-occurrencedof)

### Structure: ` errors `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` fixed `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type JointProblem

` object `

A joint the solve reports: its id, name and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The joint's name. |  |
| ` why ` | ` string ` | Yes | Why it conflicts or could not be applied. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OccurrenceDof

` object `

The degrees of freedom one occurrence keeps (6 free, 0 fixed).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | Its remaining degrees of freedom. | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "JointProblem": {
      "description": "A joint the solve reports: its id, name and why.",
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
          "description": "The joint's name.",
          "type": "string"
        },
        "why": {
          "description": "Why it conflicts or could not be applied.",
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
    "OccurrenceDof": {
      "description": "The degrees of freedom one occurrence keeps (6 free, 0 fixed).",
      "properties": {
        "dof": {
          "description": "Its remaining degrees of freedom.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "occurrence",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.edit` returns: the edited joint, the joints that disagree with the solved\nplacement, and those the solve could not apply. Unless `quiet`, also each occurrence's degrees\nof freedom and the occurrences fixed in place.",
  "properties": {
    "conflicts": {
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "dof": {
      "items": {
        "$ref": "#/$defs/OccurrenceDof"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "errors": {
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fixed": {
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "joint": {
      "description": "The edited joint, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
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
    "joint",
    "conflicts",
    "errors"
  ],
  "title": "EditJointResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
constraint: id|name (a joint made with assembly.constraint.create); type?: a rule as assembly.constraint.create takes it (the references it has must fit it; the gap carries over); offset?: the gap (mm or an expression); angle?: an angle rule's angle; flip?: true turns b over (from the new rule's way after a type change, else from how it faces now); name?; suppressed?; quiet?. Changed as joint.edit changes a joint: its values start again where its parts are → conflicts, errors, dof, fixed as joint.edit
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "assembly.constraint.edit",
  "label": "Edit Constraint",
  "panel": "",
  "params": "constraint: id|name (a joint made with assembly.constraint.create); type?: a rule as assembly.constraint.create takes it (the references it has must fit it; the gap carries over); offset?: the gap (mm or an expression); angle?: an angle rule's angle; flip?: true turns b over (from the new rule's way after a type change, else from how it faces now); name?; suppressed?; quiet?. Changed as joint.edit changes a joint: its values start again where its parts are → conflicts, errors, dof, fixed as joint.edit",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/assembly.constraint.edit.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/assembly.constraint.edit.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/assembly.constraint.edit.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/assembly.constraint.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/assembly.constraint.edit.md) | unchanged | output: modified |
| 0.52.0 (current) | unchanged | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/assembly.constraint.edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/assembly.constraint.edit.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/assembly.constraint.edit.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/assembly.constraint.edit.md) | unchanged | input: modified |
| [0.43.0](../../0.43.0/commands/assembly.constraint.edit.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/assembly.constraint.edit.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
