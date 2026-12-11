{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "form.prototype.commit",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/form.prototype.commit.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/form.prototype.commit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/form.prototype.commit.json)

Finish Form

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string \| null ` | No |  |  |
| ` operation ` | ` string \| null ` | No |  |  |
| ` targets ` | ` array ` of (` string `) | No |  | default: ` [] ` |
| ` tolerance ` | ` number \| null ` | No |  | format: ` "double" ` |


### Structure: ` targets `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "name": {
      "type": [
        "string",
        "null"
      ]
    },
    "operation": {
      "type": [
        "string",
        "null"
      ]
    },
    "targets": {
      "default": [],
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "tolerance": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "Commit",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "AnyValue"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
tolerance?: mm; operation?: new|join|cut|intersect; targets?: body names; name?. Uses staged Finish options when omitted. Fit and sew CAD patches and save the editable Form feature.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "finish",
  "id": "form.prototype.commit",
  "label": "Finish Form",
  "panel": "",
  "params": "tolerance?: mm; operation?: new|join|cut|intersect; targets?: body names; name?. Uses staged Finish options when omitted. Fit and sew CAD patches and save the editable Form feature.",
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
| [0.61.0](../../0.61.0/commands/form.prototype.commit.md) | metadata changed | input: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/form.prototype.commit.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/form.prototype.commit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/form.prototype.commit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/form.prototype.commit.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
