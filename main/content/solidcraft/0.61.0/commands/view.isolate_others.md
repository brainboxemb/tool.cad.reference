{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.isolate_others",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.isolate_others.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.isolate_others.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.isolate_others.json)

## Input JSON Schema

\`view.isolate\_others\`: how the view shows what an Isolate hid. A display setting the app keeps; the design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` pick ` | ` boolean \| null ` | No | Whether a click on a part shown transparent or wireframe selects it (true) or goes through it (false). | default: ` null ` |
| ` show ` | [` IsolateShow `](#input-json-schema-type-isolateshow) \| ` null ` | No | How the parts show: hidden, transparent or wireframe. | default: ` null ` |


### Structure: ` show `

- ` anyOf 1 ` — [` IsolateShow `](#input-json-schema-type-isolateshow)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type IsolateShow

` "hidden" ` \| ` "transparent" ` \| ` "wireframe" `

How the view shows what an Isolate hid (#8120): not at all, see-through, or as its edges.

- ` oneOf 1 ` — ` "hidden" `: Hidden, as Isolate always has.
- ` oneOf 2 ` — ` "transparent" `: Drawn faded and see-through; clicks go through it.
- ` oneOf 3 ` — ` "wireframe" `: Drawn as its edges only, faded; clicks go through it.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "IsolateShow": {
      "description": "How the view shows what an Isolate hid (#8120): not at all, see-through, or as its edges.",
      "oneOf": [
        {
          "const": "hidden",
          "description": "Hidden, as Isolate always has.",
          "type": "string"
        },
        {
          "const": "transparent",
          "description": "Drawn faded and see-through; clicks go through it.",
          "type": "string"
        },
        {
          "const": "wireframe",
          "description": "Drawn as its edges only, faded; clicks go through it.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.isolate_others`: how the view shows what an Isolate hid. A display setting the app\nkeeps; the design is not changed.",
  "properties": {
    "pick": {
      "default": null,
      "description": "Whether a click on a part shown transparent or wireframe selects it (true) or goes\nthrough it (false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "show": {
      "anyOf": [
        {
          "$ref": "#/$defs/IsolateShow"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "How the parts show: hidden, transparent or wireframe."
    }
  },
  "title": "IsolateOthersParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.isolate\_others\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` pick ` | ` boolean \| null ` | No |  |  |
| ` show ` | [` IsolateShow `](#output-json-schema-type-isolateshow) \| ` null ` | No | What was set. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` show `

- ` anyOf 1 ` — [` IsolateShow `](#output-json-schema-type-isolateshow)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type IsolateShow

` "hidden" ` \| ` "transparent" ` \| ` "wireframe" `

How the view shows what an Isolate hid (#8120): not at all, see-through, or as its edges.

- ` oneOf 1 ` — ` "hidden" `: Hidden, as Isolate always has.
- ` oneOf 2 ` — ` "transparent" `: Drawn faded and see-through; clicks go through it.
- ` oneOf 3 ` — ` "wireframe" `: Drawn as its edges only, faded; clicks go through it.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "IsolateShow": {
      "description": "How the view shows what an Isolate hid (#8120): not at all, see-through, or as its edges.",
      "oneOf": [
        {
          "const": "hidden",
          "description": "Hidden, as Isolate always has.",
          "type": "string"
        },
        {
          "const": "transparent",
          "description": "Drawn faded and see-through; clicks go through it.",
          "type": "string"
        },
        {
          "const": "wireframe",
          "description": "Drawn as its edges only, faded; clicks go through it.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.isolate_others` returns.",
  "properties": {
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
    },
    "pick": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "show": {
      "anyOf": [
        {
          "$ref": "#/$defs/IsolateShow"
        },
        {
          "type": "null"
        }
      ],
      "description": "What was set."
    }
  },
  "title": "IsolateOthersResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
show?: hidden|transparent|wireframe, pick?: bool (at least one) → what was set; how the view shows the parts an Isolate hid: not at all, see-through, or as their edges, and whether a click on them selects them (pick: true) or goes through them; display only, never opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "isolate",
  "id": "view.isolate_others",
  "label": "Show Isolated-Away Parts",
  "panel": "",
  "params": "show?: hidden|transparent|wireframe, pick?: bool (at least one) → what was set; how the view shows the parts an Isolate hid: not at all, see-through, or as their edges, and whether a click on them selects them (pick: true) or goes through them; display only, never opens a dialog",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/view.isolate_others.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.isolate_others.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.isolate_others.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.isolate_others.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.isolate_others.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.isolate_others.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
