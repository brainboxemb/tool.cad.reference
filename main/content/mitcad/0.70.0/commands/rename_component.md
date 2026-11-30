{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "rename_component",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/rename_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/rename_component.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/rename_component.json)

## Native command JSON Schema

Renames a component; its only body, default-named, is renamed with it. Result: renamed\_body (uid, name) or null. Its reference: model\_reference \{"command": "rename\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_component" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component: its uid (C2; C0 the root) or name |  |
| ` name ` | ` string ` | Yes | Its new name (unique) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_component",
    "component": "C2",
    "name": "Bracket"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a component; its only body, default-named, is renamed with it. Result: renamed_body (uid, name) or null. Its reference: model_reference {\"command\": \"rename_component\"}.",
  "examples": [
    {
      "cmd": "rename_component",
      "component": "C2",
      "name": "Bracket"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_component"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "name": {
      "description": "Its new name (unique)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "component",
    "name"
  ],
  "title": "rename_component",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `rename_component` | `component`, `name` (unique) | `renamed_body`: `uid`, `name` of the body renamed with it, or null |

## BUILD: a part's automatic name

A placed BUILD part is named after its designation (`Profile 30x30 B8
L=1000`, the library's pattern with the part's values; a second part of
the same designation `… L=1000 (1)`, as a free component name). The name
follows the designation while it is automatic:

- **Automatic** is a name equal to the designation it came from, or that
  with the ` (k)` suffix a free name adds. The record keeps that
  designation (`named_after`, set at placement and at each automatic
  rename); in a design saved without it, a name equal to the part's
  designation before the change (or with the suffix) counts as automatic.
  A name given at placement (`build_place`'s `name`), or set later
  (`rename_component`), is the user's and never changes.
