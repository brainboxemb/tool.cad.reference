{
  "referenceBackend": "solidcraft",
  "referenceCategory": "generator",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "generator.check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/generator.check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/generator.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/generator.check.json)

## Input JSON Schema

Run the checks a package declares (its \`\[\[example\]\]\` codes): each must read, print back, insert in a scratch design and measure as declared; refusals must refuse. The open design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` generator ` | ` string ` | Yes | The generator: an installed package's id, or the path of its folder. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Run the checks a package declares (its `[[example]]` codes): each must read, print back, insert\nin a scratch design and measure as declared; refusals must refuse. The open design is not\nchanged.",
  "properties": {
    "generator": {
      "description": "The generator: an installed package's id, or the path of its folder.",
      "type": "string"
    }
  },
  "required": [
    "generator"
  ],
  "title": "GeneratorCheckParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`generator.check\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` generator ` | ` string ` | Yes |  |  |
| ` passed ` | ` boolean ` | Yes |  |  |
| ` results ` | ` array ` of ([` GeneratorCheckRow `](#output-json-schema-type-generatorcheckrow)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` results `

- ` Array item ` — [` GeneratorCheckRow `](#output-json-schema-type-generatorcheckrow)

### Referenced types

#### Output JSON Schema type GeneratorCheckRow

` object `

One checked code.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` code ` | ` string ` | Yes |  |  |
| ` ok ` | ` boolean ` | Yes |  |  |
| ` problems ` | ` array ` of (` string `) | Yes | What was wrong; empty when \`ok\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "GeneratorCheckRow": {
      "description": "One checked code.",
      "properties": {
        "code": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "ok": {
          "type": "boolean"
        },
        "problems": {
          "description": "What was wrong; empty when `ok`.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "code",
        "ok",
        "problems"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `generator.check` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "generator": {
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "passed": {
      "type": "boolean"
    },
    "results": {
      "items": {
        "$ref": "#/$defs/GeneratorCheckRow"
      },
      "type": "array"
    }
  },
  "required": [
    "generator",
    "passed",
    "results"
  ],
  "title": "GeneratorCheckResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
generator: an installed package's id or its folder → generator, passed, results: [{code, ok, problems}]. Runs the package's declared [[example]] codes, each in a scratch design: it must read, print back as itself, insert and measure as declared (volume, bounding box, faces), and an invalid example must be refused; the open design is not changed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "generator.check",
  "label": "Check Generator",
  "panel": "",
  "params": "generator: an installed package's id or its folder → generator, passed, results: [{code, ok, problems}]. Runs the package's declared [[example]] codes, each in a scratch design: it must read, print back as itself, insert and measure as declared (volume, bounding box, faces), and an invalid example must be refused; the open design is not changed",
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
