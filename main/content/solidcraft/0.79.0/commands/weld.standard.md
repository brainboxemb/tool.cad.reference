{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.standard",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.standard.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.standard.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.standard.json)

## Input JSON Schema

Set, clear or read the design's weld symbol standard (#24180 W42).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clear ` | ` boolean \| null ` | No | True: remove the design's standard. Without standard or clear it is only read. | default: ` null ` |
| ` standard ` | ` string \| null ` | No | iso2553\_2019\_a, iso2553\_2019\_b or aws\_a2\_4\_2020: the standard to set. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set, clear or read the design's weld symbol standard (#24180 W42).",
  "properties": {
    "clear": {
      "default": null,
      "description": "True: remove the design's standard. Without standard or clear it is only read.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "standard": {
      "default": null,
      "description": "iso2553_2019_a, iso2553_2019_b or aws_a2_4_2020: the standard to set.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "WeldDesignStandardParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The design's weld symbol standard after the command.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` standard ` | ` string \| null ` | Yes | The standard, or null when the design has none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The design's weld symbol standard after the command.",
  "properties": {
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
    "standard": {
      "description": "The standard, or null when the design has none.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "standard"
  ],
  "title": "WeldDesignStandard",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
standard?: iso2553_2019_a|iso2553_2019_b|aws_a2_4_2020, sets the design's weld symbol standard: every weld's symbol_standard is rewritten to it in one undo step, under AWS a fillet sized by its throat a taking the equal leg z = a·√2 (refused, naming the weld, when one has no symbol under it), a new weld takes it when it names none and is refused when it names another; clear?: true removes it, only in a design with no welds; neither: reads it → standard (null when none)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.standard",
  "label": "Weld Standard",
  "panel": "",
  "params": "standard?: iso2553_2019_a|iso2553_2019_b|aws_a2_4_2020, sets the design's weld symbol standard: every weld's symbol_standard is rewritten to it in one undo step, under AWS a fillet sized by its throat a taking the equal leg z = a·√2 (refused, naming the weld, when one has no symbol under it), a new weld takes it when it names none and is refused when it names another; clear?: true removes it, only in a design with no welds; neither: reads it → standard (null when none)",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
