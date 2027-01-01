{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_feature",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_feature.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_feature.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_feature.json)

## Native command JSON Schema

Renames a feature. Its reference: model\_reference \{"command": "rename\_feature"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_feature" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | Its new name | minLength: ` 1 ` |
| ` uid ` | ` string ` | Yes | The feature | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_feature",
    "name": "Base",
    "uid": "F2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a feature. Its reference: model_reference {\"command\": \"rename_feature\"}.",
  "examples": [
    {
      "cmd": "rename_feature",
      "name": "Base",
      "uid": "F2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_feature"
    },
    "name": {
      "description": "Its new name",
      "minLength": 1,
      "type": "string"
    },
    "uid": {
      "description": "The feature",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid",
    "name"
  ],
  "title": "rename_feature",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `rename_feature` | `uid`, `name` | |

#### Commands > Timeline and parameters > Feature names are not unique

Features may share a name: a sketch and the extrude made from it can both
be named `Holder` (`add_feature`, `sketch.create` and `rename_feature`
take a name in use; an empty name is refused). Default names
(`Extrude3`) skip the names in use. The model's own references,
the timeline and the application go by uid; other names are unique
(bodies, components, parameters, annotations, drawings).

## The name a feature takes by default

`edit_feature` with **`name`** renames the feature in the edit's undo step
(`Edit Base plate`), also when the definition stays as it was; a name given
wins over `follow_kind`. The rules are `rename_feature`'s ([Feature names
are not unique](#feature-names-are-not-unique)).
