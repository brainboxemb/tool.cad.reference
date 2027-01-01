{
  "referenceBackend": "solidcraft",
  "referenceCategory": "generator",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "generator.code",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/generator.code.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/generator.code.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/generator.code.json)

## Input JSON Schema

Print parameters as an ordering code.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` generator ` | ` string ` | Yes | The generator: an installed package's id, or the path of its folder. |  |
| ` parameters ` | ` object ` | Yes | The field values, by name (the \`fields\` a parse gives): text, numbers or true/false. |  |
| ` template ` | ` string \| null ` | No | Print with this template (its pattern as written); default: the first that can say them. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Print parameters as an ordering code.",
  "properties": {
    "generator": {
      "description": "The generator: an installed package's id, or the path of its folder.",
      "type": "string"
    },
    "parameters": {
      "additionalProperties": true,
      "description": "The field values, by name (the `fields` a parse gives): text, numbers or true/false.",
      "type": "object"
    },
    "template": {
      "description": "Print with this template (its pattern as written); default: the first that can say them.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "generator",
    "parameters"
  ],
  "title": "GeneratorCodeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`generator.code\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` code ` | ` string ` | Yes |  |  |
| ` template ` | ` string ` | Yes | The template that printed it, as written. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `generator.code` returns.",
  "properties": {
    "code": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "template": {
      "description": "The template that printed it, as written.",
      "type": "string"
    }
  },
  "required": [
    "code",
    "template"
  ],
  "title": "GeneratorCodeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
generator: an installed package's id or its folder; parameters: the field values by name; template?: print with this template's pattern → code, template. A value the template cannot say (outside its list or range) is an error naming the field
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "generator.code",
  "label": "Print Ordering Code",
  "panel": "",
  "params": "generator: an installed package's id or its folder; parameters: the field values by name; template?: print with this template's pattern → code, template. A value the template cannot say (outside its list or range) is an error naming the field",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
