{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.link_mode",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.link_mode.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.link_mode.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.link_mode.json)

## Input JSON Schema

Change how a link keeps its linked design, reading that design again: as one component (\`structure: false\`), or as a subassembly (its components kept) whose occurrences are each rigid (moving as one, as the design was saved) or flexible (the design's joints are joints here too, on that occurrence's own copy of its components). Making an occurrence rigid needs no reading of the linked design; anything else reads it again. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The linked component, by id or name. |  |
| ` flexible ` | ` boolean \| null ` | No | Flexible (true) or rigid (false). Default: each occurrence as it is. Flexible needs \`structure\`. | default: ` null ` |
| ` occurrence ` | [` OccurrenceRef `](#input-json-schema-type-occurrenceref) | No | One of its occurrences, by id or name: \`flexible\` is then for that occurrence only. Default: every occurrence. |  |
| ` structure ` | ` boolean \| null ` | No | Keep the linked design's own components as components inside the linked one. Default: as the link is. | default: ` null ` |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type OccurrenceRef

` number \| string `

An occurrence's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "OccurrenceRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change how a link keeps its linked design, reading that design again: as one component\n(`structure: false`), or as a subassembly (its components kept) whose occurrences are each\nrigid (moving as one, as the design was saved) or flexible (the design's joints are joints\nhere too, on that occurrence's own copy of its components). Making an occurrence rigid needs\nno reading of the linked design; anything else reads it again. One undo step.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The linked component, by id or name."
    },
    "flexible": {
      "default": null,
      "description": "Flexible (true) or rigid (false). Default: each occurrence as it is. Flexible needs\n`structure`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceRef",
      "description": "One of its occurrences, by id or name: `flexible` is then for that occurrence only.\nDefault: every occurrence."
    },
    "structure": {
      "default": null,
      "description": "Keep the linked design's own components as components inside the linked one. Default:\nas the link is.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "component"
  ],
  "title": "LinkModeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.link\_mode\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The linked component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` flexible ` | ` array ` of (` integer `) | Yes | Its occurrences that are flexible now, by id. The others are rigid. |  |
| ` joints ` | ` integer ` | Yes | The linked design's joints that each flexible occurrence has: 0 when none is flexible. | minimum: ` 0 `; format: ` "uint" ` |
| ` structure ` | ` boolean ` | Yes | Whether the link now keeps the design's components. |  |
| ` subcomponents ` | ` integer ` | Yes | The components it keeps inside the linked one. | minimum: ` 0 `; format: ` "uint" ` |
| ` warnings ` | ` array ` of (` string `) | Yes | What did not come across, and joints that no longer solve. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` flexible `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.link_mode` returns.",
  "properties": {
    "component": {
      "description": "The linked component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "flexible": {
      "description": "Its occurrences that are flexible now, by id. The others are rigid.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "joints": {
      "description": "The linked design's joints that each flexible occurrence has: 0 when none is flexible.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "structure": {
      "description": "Whether the link now keeps the design's components.",
      "type": "boolean"
    },
    "subcomponents": {
      "description": "The components it keeps inside the linked one.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "warnings": {
      "description": "What did not come across, and joints that no longer solve.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "component",
    "structure",
    "flexible",
    "subcomponents",
    "joints",
    "warnings"
  ],
  "title": "LinkModeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name of a linked component; occurrence?: id or name of one of its occurrences, to make that one flexible or rigid (default: every occurrence); structure?: bool (keep the linked design's own components as components inside it; default: as the link is); flexible?: bool (true: the linked design's joints are joints here too, on that occurrence's own copy of its components, so they move by them there and two occurrences can stand in different poses; false: rigid, it moves as one and shows the design as it was saved, which needs no reading of the design; default: each occurrence as it is; needs structure) — changes how the link keeps its design, reading the design again except to make an occurrence rigid, as one undo step → component, structure, flexible (the flexible occurrences, by id), subcomponents, joints (the design's joints each flexible occurrence has; 0 when none is flexible), warnings (also when the design has no components to keep, or no joints, so nothing is flexible)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "chain",
  "id": "component.link_mode",
  "label": "Change Link Mode",
  "panel": "",
  "params": "component: id or name of a linked component; occurrence?: id or name of one of its occurrences, to make that one flexible or rigid (default: every occurrence); structure?: bool (keep the linked design's own components as components inside it; default: as the link is); flexible?: bool (true: the linked design's joints are joints here too, on that occurrence's own copy of its components, so they move by them there and two occurrences can stand in different poses; false: rigid, it moves as one and shows the design as it was saved, which needs no reading of the design; default: each occurrence as it is; needs structure) — changes how the link keeps its design, reading the design again except to make an occurrence rigid, as one undo step → component, structure, flexible (the flexible occurrences, by id), subcomponents, joints (the design's joints each flexible occurrence has; 0 when none is flexible), warnings (also when the design has no components to keep, or no joints, so nothing is flexible)",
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
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
