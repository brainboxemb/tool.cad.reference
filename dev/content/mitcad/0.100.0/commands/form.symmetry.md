{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "form.symmetry",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/form.symmetry.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/form.symmetry.json)

Feature definitions \> form \> Form commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/form.symmetry.json)

## Native command JSON Schema

Makes the cage symmetric about a plane, or takes the symmetry away; refused when a face crosses the plane. Its reference: model\_reference \{"command": "form.symmetry"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.symmetry" ` | Yes |  |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` center ` | ` array ` of (` number `) | No | Where an axis name puts the plane; left out: the middle of the cage's box | minItems: ` 3 `; maxItems: ` 3 ` |
| ` plane ` | ` string ` \| ` object ` \| ` null ` | No | The plane; null (or left out): none, the mirrored half becomes the cage's own |  |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |


### Structure: ` center `

- ` Array item ` — ` number `

### Structure: ` plane `

- ` anyOf 1 ` — ` string ` \| ` object `: The plane: "x", "y" or "z" (the plane square to that axis through center), or \{"origin": \[x, y, z\], "normal": \[x, y, z\]\} (the half on the side the normal points to is kept)
    - ` oneOf 1 ` — ` string `: enum: ` ["x", "y", "z"] `
    - ` oneOf 2 ` — ` object `
        - ` normal ` — ` array ` of (` number `) (required in this object): Its normal; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
        - ` origin ` — ` array ` of (` number `) (required in this object): A point of the plane; minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
- ` anyOf 2 ` — ` null `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "form.symmetry",
    "form": "F1",
    "plane": "x"
  },
  {
    "cmd": "form.symmetry",
    "form": "F1",
    "plane": null
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes the cage symmetric about a plane, or takes the symmetry away; refused when a face crosses the plane. Its reference: model_reference {\"command\": \"form.symmetry\"}.",
  "examples": [
    {
      "cmd": "form.symmetry",
      "form": "F1",
      "plane": "x"
    },
    {
      "cmd": "form.symmetry",
      "form": "F1",
      "plane": null
    }
  ],
  "properties": {
    "center": {
      "description": "Where an axis name puts the plane; left out: the middle of the cage's box",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "form.symmetry"
    },
    "form": {
      "description": "The Form (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "plane": {
      "anyOf": [
        {
          "description": "The plane: \"x\", \"y\" or \"z\" (the plane square to that axis through center), or {\"origin\": [x, y, z], \"normal\": [x, y, z]} (the half on the side the normal points to is kept)",
          "oneOf": [
            {
              "enum": [
                "x",
                "y",
                "z"
              ],
              "type": "string"
            },
            {
              "additionalProperties": false,
              "properties": {
                "normal": {
                  "description": "Its normal",
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                },
                "origin": {
                  "description": "A point of the plane",
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "required": [
                "origin",
                "normal"
              ],
              "type": "object"
            }
          ]
        },
        {
          "type": "null"
        }
      ],
      "description": "The plane; null (or left out): none, the mirrored half becomes the cage's own"
    },
    "preview": {
      "default": false,
      "description": "Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "form"
  ],
  "title": "form.symmetry",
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

Feature definitions > form > Form commands

| Command | Fields | Result |
|---|---|---|
| `form.symmetry` | `form`, `plane` (null: none, the mirrored half becomes the cage's own; `"x"`, `"y"`, `"z"` through `center`, default the middle of the cage's box; or `{"origin", "normal"}`: the half on the side the normal points to is kept, the other becomes its mirror image), `center`, `preview` | refused when a face crosses the plane (`a face of the cage crosses the symmetry plane: insert an edge loop on the plane first`) |
