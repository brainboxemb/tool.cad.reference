{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.fit_curves_to_section",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.fit_curves_to_section.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.fit_curves_to_section.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.fit_curves_to_section.json)

## Input JSON Schema

Fit lines and arcs to the section of a mesh or solid body with the sketch plane, and add them to the active sketch as normal (unlinked) geometry. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | [` BodyName `](#input-json-schema-type-bodyname) | Yes | The body to cut with the sketch plane. |  |


### Referenced types

#### Input JSON Schema type BodyName

` string `

A body's name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BodyName": {
      "description": "A body's name.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Fit lines and arcs to the section of a mesh or solid body with the sketch plane, and add them\nto the active sketch as normal (unlinked) geometry. One undo step.",
  "properties": {
    "body": {
      "$ref": "#/$defs/BodyName",
      "description": "The body to cut with the sketch plane."
    }
  },
  "required": [
    "body"
  ],
  "title": "FitCurvesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.fit\_curves\_to\_section\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves added. |  |
| ` created ` | ` not specified ` | No | What the command added to the sketch, as every sketch command reports it (the engine adds it): \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.fit_curves_to_section` returns.",
  "properties": {
    "created": {
      "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
    },
    "curves": {
      "description": "The ids of the curves added.",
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
    }
  },
  "required": [
    "curves"
  ],
  "title": "FitSectionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name (a mesh or solid body): its section with the sketch plane, fitted with lines and arcs, as normal (unlinked) geometry. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "fit_section",
  "id": "sketch.fit_curves_to_section",
  "label": "Fit Curves to Mesh Section",
  "panel": "REFERENCE",
  "params": "body: name (a mesh or solid body): its section with the sketch plane, fitted with lines and arcs, as normal (unlinked) geometry. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/sketch.fit_curves_to_section.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.fit_curves_to_section.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.fit_curves_to_section.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.fit_curves_to_section.md) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.fit_curves_to_section.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.fit_curves_to_section.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.fit_curves_to_section.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.fit_curves_to_section.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.fit_curves_to_section.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.fit_curves_to_section.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.fit_curves_to_section.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
