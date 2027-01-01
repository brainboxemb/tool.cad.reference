{
  "referenceBackend": "solidcraft",
  "referenceCategory": "generator",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "generator.template",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/generator.template.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/generator.template.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/generator.template.json)

## Input JSON Schema

Try a field template alone: read a code into fields, or print fields as a code. Every field needs its own spec, as \`\{length: int 40..2000\}\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` template ` | ` string ` | Yes | The template, at most 256 characters. |  |
| ` code ` | ` string \| null ` | No | A code to read. Give this or \`parameters\`. |  |
| ` parameters ` | ` object \| null ` | No | Field values to print. Give this or \`code\`. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Try a field template alone: read a code into fields, or print fields as a code. Every field\nneeds its own spec, as `{length: int 40..2000}`.",
  "properties": {
    "code": {
      "description": "A code to read. Give this or `parameters`.",
      "type": [
        "string",
        "null"
      ]
    },
    "parameters": {
      "additionalProperties": true,
      "description": "Field values to print. Give this or `code`.",
      "type": [
        "object",
        "null"
      ]
    },
    "template": {
      "description": "The template, at most 256 characters.",
      "type": "string"
    }
  },
  "required": [
    "template"
  ],
  "title": "GeneratorTemplateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`generator.template\` returns: the fields of a code, or a code for fields.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` prefixes ` | ` array ` of (` string `) | Yes | What every code of the template starts with. |  |
| ` code ` | ` string \| null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` parameters ` | ` object \| null ` | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` prefixes `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `generator.template` returns: the fields of a code, or a code for fields.",
  "properties": {
    "code": {
      "type": [
        "string",
        "null"
      ]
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
    "parameters": {
      "additionalProperties": true,
      "type": [
        "object",
        "null"
      ]
    },
    "prefixes": {
      "description": "What every code of the template starts with.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "prefixes"
  ],
  "title": "GeneratorTemplateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
template: a field template such as MGN{size: 7|9|12|15}R{length: int 40..2000}; code?: a code to read, or parameters?: field values to print → parameters? or code?, prefixes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "generator.template",
  "label": "Try Code Template",
  "panel": "",
  "params": "template: a field template such as MGN{size: 7|9|12|15}R{length: int 40..2000}; code?: a code to read, or parameters?: field values to print → parameters? or code?, prefixes",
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
