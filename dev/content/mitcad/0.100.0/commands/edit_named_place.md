{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_named_place",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_named_place.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_named_place.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_named_place.json)

## Native command JSON Schema

Renames a Named Place, names another place with it, or shows or hides its label. Links follow a rename in the same undo step. Result: changed. Its reference: model\_reference \{"command": "edit\_named\_place"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_named_place" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The Named Place (P2), as the notebook query lists it | minLength: ` 1 ` |
| ` name ` | ` string ` | No | Its new name |  |
| ` target ` | ` object ` | No | What the comment is pinned to: \{"feature"\}, \{"body"\} with face, edge or vertex, \{"sketch"\} with curve, point, constraint or dimension, \{"parameter"\}, \{"at": \[x, y, z\]\} (mm in its component's coordinates) with component, \{"cam\_setup"\}, \{"cam\_operation"\} or \{"cam\_pattern"\} with an id, or \{"design": true\} (the whole design, also an empty one); occurrence places a body or a point's component |  |
| ` visible ` | ` boolean ` | No | Whether its label is shown in the view |  |


### Structure: ` target `

- ` at ` — ` array ` of (` number `): A free point, mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` body ` — ` string `: A body (F2.b0)
- ` cam_operation ` — ` integer `: A CAM operation, by its id, alone; minimum: ` 1 `
- ` cam_pattern ` — ` integer `: A toolpath pattern, by the id of one of its operations, alone; minimum: ` 1 `
- ` cam_setup ` — ` integer `: A CAM setup, by its id, alone; minimum: ` 1 `
- ` component ` — ` string \| null `: The component a free point is in; left out, "" or null: the root
- ` constraint ` — ` string `: A sketch's constraint (k\<n\>)
- ` curve ` — ` string `: A sketch's curve (c\<n\>)
- ` design ` — ` true `: The whole design, alone: no place, never orphaned
- ` dimension ` — ` string `: A sketch's dimension (k\<n\>)
- ` edge ` — ` string `: An edge of the body, by its name
- ` face ` — ` string `: A face of the body, by its name
- ` feature ` — ` string `: A feature (F3)
- ` occurrence ` — ` string `: The occurrence that places the body or the point's component (O1/O4); "" the root's
- ` parameter ` — ` string `: A parameter, by its name
- ` point ` — ` string `: A sketch's point (p\<n\>)
- ` sketch ` — ` string `: A sketch (its uid), with one of curve, point, constraint and dimension
- ` vertex ` — ` string `: A vertex of the body, by its name

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_named_place",
    "id": "P1",
    "name": "Upper seat"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a Named Place, names another place with it, or shows or hides its label. Links follow a rename in the same undo step. Result: changed. Its reference: model_reference {\"command\": \"edit_named_place\"}.",
  "examples": [
    {
      "cmd": "edit_named_place",
      "id": "P1",
      "name": "Upper seat"
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_named_place"
    },
    "id": {
      "description": "The Named Place (P2), as the notebook query lists it",
      "minLength": 1,
      "type": "string"
    },
    "name": {
      "description": "Its new name",
      "type": "string"
    },
    "target": {
      "additionalProperties": false,
      "description": "What the comment is pinned to: {\"feature\"}, {\"body\"} with face, edge or vertex, {\"sketch\"} with curve, point, constraint or dimension, {\"parameter\"}, {\"at\": [x, y, z]} (mm in its component's coordinates) with component, {\"cam_setup\"}, {\"cam_operation\"} or {\"cam_pattern\"} with an id, or {\"design\": true} (the whole design, also an empty one); occurrence places a body or a point's component",
      "properties": {
        "at": {
          "description": "A free point, mm",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "body": {
          "description": "A body (F2.b0)",
          "type": "string"
        },
        "cam_operation": {
          "description": "A CAM operation, by its id, alone",
          "minimum": 1,
          "type": "integer"
        },
        "cam_pattern": {
          "description": "A toolpath pattern, by the id of one of its operations, alone",
          "minimum": 1,
          "type": "integer"
        },
        "cam_setup": {
          "description": "A CAM setup, by its id, alone",
          "minimum": 1,
          "type": "integer"
        },
        "component": {
          "description": "The component a free point is in; left out, \"\" or null: the root",
          "type": [
            "string",
            "null"
          ]
        },
        "constraint": {
          "description": "A sketch's constraint (k<n>)",
          "type": "string"
        },
        "curve": {
          "description": "A sketch's curve (c<n>)",
          "type": "string"
        },
        "design": {
          "const": true,
          "description": "The whole design, alone: no place, never orphaned",
          "type": "boolean"
        },
        "dimension": {
          "description": "A sketch's dimension (k<n>)",
          "type": "string"
        },
        "edge": {
          "description": "An edge of the body, by its name",
          "type": "string"
        },
        "face": {
          "description": "A face of the body, by its name",
          "type": "string"
        },
        "feature": {
          "description": "A feature (F3)",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence that places the body or the point's component (O1/O4); \"\" the root's",
          "type": "string"
        },
        "parameter": {
          "description": "A parameter, by its name",
          "type": "string"
        },
        "point": {
          "description": "A sketch's point (p<n>)",
          "type": "string"
        },
        "sketch": {
          "description": "A sketch (its uid), with one of curve, point, constraint and dimension",
          "type": "string"
        },
        "vertex": {
          "description": "A vertex of the body, by its name",
          "type": "string"
        }
      },
      "type": "object"
    },
    "visible": {
      "description": "Whether its label is shown in the view",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "edit_named_place",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Notebook

| Command | Fields | Result |
|---|---|---|
| `edit_named_place` | `id`, any of `name`, `target`, `visible` | `changed` |
