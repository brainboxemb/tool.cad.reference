{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.execution_class",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.execution_class.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.execution_class.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.execution_class.json)

## Input JSON Schema

Set, clear or read the design's execution class to EN 1090-2 (#24180 W43).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` class ` | ` string \| null ` | No | EXC1, EXC2, EXC3 or EXC4: the class to set. | default: ` null ` |
| ` clear ` | ` boolean \| null ` | No | True: remove the class. Without class or clear the class is only read. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set, clear or read the design's execution class to EN 1090-2 (#24180 W43).",
  "properties": {
    "class": {
      "default": null,
      "description": "EXC1, EXC2, EXC3 or EXC4: the class to set.",
      "type": [
        "string",
        "null"
      ]
    },
    "clear": {
      "default": null,
      "description": "True: remove the class. Without class or clear the class is only read.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "WeldExecutionClassParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The design's execution class after the command.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` execution_class ` | ` string \| null ` | Yes | EXC1 to EXC4, or null when the design has none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The design's execution class after the command.",
  "properties": {
    "execution_class": {
      "description": "EXC1 to EXC4, or null when the design has none.",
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
    }
  },
  "required": [
    "execution_class"
  ],
  "title": "WeldExecutionClass",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
class?: EXC1|EXC2|EXC3|EXC4, sets the design's execution class to EN 1090-2; clear?: true removes it; neither: reads it → execution_class (null when none). The class is saved as given; nothing is derived from it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.execution_class",
  "label": "Execution Class",
  "panel": "",
  "params": "class?: EXC1|EXC2|EXC3|EXC4, sets the design's execution class to EN 1090-2; clear?: true removes it; neither: reads it → execution_class (null when none). The class is saved as given; nothing is derived from it",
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
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
