{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_parameter_name",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_parameter_name.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_parameter_name.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_parameter_name.json)

## Native command JSON Schema

Gives a named parameter its automatic name back, writing its value into the expressions that used the name. Result: name (the automatic name), rewritten. Its reference: model\_reference \{"command": "remove\_parameter\_name"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_parameter_name" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The parameter by its name | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_parameter_name",
    "name": "width"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gives a named parameter its automatic name back, writing its value into the expressions that used the name. Result: name (the automatic name), rewritten. Its reference: model_reference {\"command\": \"remove_parameter_name\"}.",
  "examples": [
    {
      "cmd": "remove_parameter_name",
      "name": "width"
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_parameter_name"
    },
    "name": {
      "description": "The parameter by its name",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "remove_parameter_name",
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
| `remove_parameter_name` | `name`: a dimension's or a feature's parameter (or a driven dimension's reference) | `name`: its automatic name now (the next free `d<n>`), `rewritten`: the parameters whose expressions were rewritten ([Values](#values)) |

## Values

- **Removing a name**: `remove_parameter_name` gives a
  parameter a dimension or a feature owns (or a driven dimension's
  reference) its automatic name back, the next free `d<n>` as a new
  dimension parameter would get (`d1` again when nothing took it
  meanwhile). It is a rename: the expressions and limits that use the
  name are rewritten (the result's `rewritten` lists them),
  configurations, bindings and comments follow, features keep the
  parameter (they refer to it by id), all in one undo step (`Remove Name
  width`), and it is refused for what a rename refuses. A name that is
  automatic already (`d3`) stays, with no undo step; a user parameter
  has no automatic name and is refused (`gap is a user parameter: …`).
  The sketch's dimension editor runs it when the `name = ` before the
  value is deleted (`app/COMMANDS.md`). Tests: `remove_name_tests`
  (core/model-tests/sketch-refs).
