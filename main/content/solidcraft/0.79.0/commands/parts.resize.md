{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parts",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parts.resize",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parts.resize.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parts.resize.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parts.resize.json)

## Input JSON Schema

Change an inserted standard part's size or length, rebuilding it in place; its joints keep it seated. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` number \| string ` | Yes | The part's component, by id or name. |  |
| ` length ` | ` number \| null ` | No | For screws, bolts, set screws, pins and wood screws: the length in mm, inch parts too (default: a standard length near 2.5 diameters); for a tee nut, its overall height, one of its size's (default: the lowest). | default: ` null `; maximum: ` 2000 `; exclusiveMinimum: ` 0 ` |
| ` size ` | ` string \| null ` | No | The new size (default: the part's). | default: ` null ` |
| ` thread ` | ` string \| null ` | No | \`cosmetic\` or \`modeled\`, as \`parts.insert\` takes it (left out: as the part has it). | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change an inserted standard part's size or length, rebuilding it in place; its joints keep it\nseated. One undo step.",
  "properties": {
    "component": {
      "description": "The part's component, by id or name.",
      "type": [
        "number",
        "string"
      ]
    },
    "length": {
      "default": null,
      "description": "For screws, bolts, set screws, pins and wood screws: the length in mm, inch parts too (default: a standard length near 2.5 diameters); for a tee nut, its overall height, one of its size's (default: the lowest).",
      "exclusiveMinimum": 0,
      "maximum": 2000,
      "type": [
        "number",
        "null"
      ]
    },
    "size": {
      "default": null,
      "description": "The new size (default: the part's).",
      "type": [
        "string",
        "null"
      ]
    },
    "thread": {
      "default": null,
      "description": "`cosmetic` or `modeled`, as `parts.insert` takes it (left out: as the part has it).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "component"
  ],
  "title": "PartsResizeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parts.resize\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` length ` | ` number \| null ` | Yes | Its length (mm), for a part that has one; else \`null\`. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The component's new name. |  |
| ` size ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` thread ` | ` string \| null ` | No | How its thread is made now (\`cosmetic\` or \`modeled\`), for a part with a metric thread. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parts.resize` returns.",
  "properties": {
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "length": {
      "description": "Its length (mm), for a part that has one; else `null`.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The component's new name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "size": {
      "type": "string"
    },
    "thread": {
      "description": "How its thread is made now (`cosmetic` or `modeled`), for a part with a metric thread.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "component",
    "name",
    "size",
    "length"
  ],
  "title": "ResizedPart",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id|name of an inserted part; size?; length? — rebuilds it (joints keep it seated); thread?: cosmetic | modeled, as parts.insert takes it (left out: as the part has it)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "scale",
  "id": "parts.resize",
  "label": "Change Part Size",
  "panel": "",
  "params": "component: id|name of an inserted part; size?; length? — rebuilds it (joints keep it seated); thread?: cosmetic | modeled, as parts.insert takes it (left out: as the part has it)",
  "ribbon": [
    {
      "group": "Library",
      "in_menu": false,
      "label": "Resize Part",
      "tab": "Insert"
    }
  ],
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified, output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
