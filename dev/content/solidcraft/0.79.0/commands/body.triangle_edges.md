{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "body.triangle_edges",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/body.triangle_edges.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/body.triangle_edges.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/body.triangle_edges.json)

## Input JSON Schema

Draw mesh bodies with or without their triangles' sides as faint lines.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array \| null ` | No | Several mesh bodies, by name. Give this or \`body\`. | default: ` null ` |
| ` body ` | ` string \| null ` | No | The mesh body, by name. Give this or \`bodies\`. | default: ` null ` |
| ` show ` | ` boolean \| null ` | No | \`true\` (the default) draws each side of the bodies' triangles as a faint line, in every visual style and with their edge lines hidden too; \`false\` draws only their outlines. | default: ` null ` |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw mesh bodies with or without their triangles' sides as faint lines.",
  "properties": {
    "bodies": {
      "default": null,
      "description": "Several mesh bodies, by name. Give this or `body`.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "body": {
      "default": null,
      "description": "The mesh body, by name. Give this or `bodies`.",
      "type": [
        "string",
        "null"
      ]
    },
    "show": {
      "default": null,
      "description": "`true` (the default) draws each side of the bodies' triangles as a faint line, in every\nvisual style and with their edge lines hidden too; `false` draws only their outlines.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "BodyTriangleEdgesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`body.triangle\_edges\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies set. |  |
| ` show ` | ` boolean ` | Yes | Whether they now draw their triangle edges. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `body.triangle_edges` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies set.",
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
    },
    "show": {
      "description": "Whether they now draw their triangle edges.",
      "type": "boolean"
    }
  },
  "required": [
    "bodies",
    "show"
  ],
  "title": "BodyTriangleEdgesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: a mesh body's name, or bodies: several; show?: bool (default true): true draws each side of their triangles as a faint line in every visual style, edge lines shown or not, to inspect a mesh; false draws only their outlines; refused for a body that is not a mesh; saved in the design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "body.triangle_edges",
  "label": "Triangle Edges",
  "panel": "",
  "params": "body: a mesh body's name, or bodies: several; show?: bool (default true): true draws each side of their triangles as a faint line in every visual style, edge lines shown or not, to inspect a mesh; false draws only their outlines; refused for a body that is not a mesh; saved in the design",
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
