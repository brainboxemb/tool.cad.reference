{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "inspect.analysis",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/inspect.analysis.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/inspect.analysis.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/inspect.analysis.json)

## Input JSON Schema

Say which view analysis is on (zebra, draft, overhang, curvature map, environment map, accessibility, continuity, isocurves or curvature combs: one at a time), or turn it off.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` off ` | ` boolean \| null ` | No | Turn the view analysis on now off. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Say which view analysis is on (zebra, draft, overhang, curvature map, environment map,\naccessibility, continuity, isocurves or curvature combs: one at a time), or turn it off.",
  "properties": {
    "off": {
      "default": null,
      "description": "Turn the view analysis on now off.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "AnalysisParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.analysis\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | The command id of the view analysis on (after \`off\`), or null when none is. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.analysis` returns.",
  "properties": {
    "active": {
      "description": "The command id of the view analysis on (after `off`), or null when none is.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "active"
  ],
  "title": "AnalysisState",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
off?: true turns the view analysis on now off. → active: the command id of the view analysis on (inspect.zebra, inspect.draft, inspect.overhang, inspect.curvature_map, inspect.environment_map, inspect.accessibility, inspect.thickness, inspect.continuity, inspect.isocurve or inspect.curvature_comb), or null. One is on at a time: turning one on turns the one on before off. Read-only without `off`
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "zebra",
  "id": "inspect.analysis",
  "label": "View Analysis",
  "panel": "",
  "params": "off?: true turns the view analysis on now off. → active: the command id of the view analysis on (inspect.zebra, inspect.draft, inspect.overhang, inspect.curvature_map, inspect.environment_map, inspect.accessibility, inspect.thickness, inspect.continuity, inspect.isocurve or inspect.curvature_comb), or null. One is on at a time: turning one on turns the one on before off. Read-only without `off`",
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
| [0.61.0](../../0.61.0/commands/inspect.analysis.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.analysis.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/inspect.analysis.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.analysis.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.analysis.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.analysis.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/inspect.analysis.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.analysis.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.analysis.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/inspect.analysis.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.analysis.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
