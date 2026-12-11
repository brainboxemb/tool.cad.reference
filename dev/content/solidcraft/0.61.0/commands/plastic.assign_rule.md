{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plastic",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "plastic.assign_rule",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/plastic.assign_rule.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/plastic.assign_rule.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/plastic.assign_rule.json)

## Input JSON Schema

Assign a plastic rule to bodies, or take theirs away. Plastic features on those bodies take the rule's draft and clearance as defaults.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` string ` \| ` array ` of (` string `) | Yes | The bodies, by name: 1 to 10 000. |  |
| ` rule ` | ` string \| null ` | No | The rule, by name, as \`plastic.rules\` lists it. Empty or left out: the bodies have no rule of their own, so the active rule applies. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Assign a plastic rule to bodies, or take theirs away. Plastic features on those bodies take\nthe rule's draft and clearance as defaults.",
  "properties": {
    "bodies": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "The bodies, by name: 1 to 10 000."
    },
    "rule": {
      "description": "The rule, by name, as `plastic.rules` lists it. Empty or left out: the bodies have no\nrule of their own, so the active rule applies.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "bodies"
  ],
  "title": "AssignRuleParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`plastic.assign\_rule\` returns: the bodies and the rule they now have, or \`null\` for none.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes |  |  |
| ` rule ` | ` string \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `plastic.assign_rule` returns: the bodies and the rule they now have, or `null` for\nnone.",
  "properties": {
    "bodies": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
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
    "rule": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "bodies",
    "rule"
  ],
  "title": "AssignRuleResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies: [names]; rule: name (empty: no rule) — plastic features on these bodies take its draft and clearance as defaults
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "plastic_assign",
  "id": "plastic.assign_rule",
  "label": "Assign Plastic Rule",
  "panel": "SETUP",
  "params": "bodies: [names]; rule: name (empty: no rule) — plastic features on these bodies take its draft and clearance as defaults",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "PLASTIC"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/plastic.assign_rule.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plastic.assign_rule.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/plastic.assign_rule.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plastic.assign_rule.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plastic.assign_rule.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/plastic.assign_rule.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/plastic.assign_rule.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plastic.assign_rule.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/plastic.assign_rule.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/plastic.assign_rule.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/plastic.assign_rule.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
