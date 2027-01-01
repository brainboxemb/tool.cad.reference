{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_design_summary",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_design_summary.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_design_summary.json)

Properties \> Design properties

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_design_summary.json)

## Native command JSON Schema

Sets the design's summary and Component name; a field left out keeps its value, an empty text removes it. Result: changed, summary, component\_name. Its reference: model\_reference \{"command": "set\_design\_summary"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_design_summary" ` | Yes |  |  |
| ` author ` | ` string ` | No | Its author |  |
| ` comments ` | ` string ` | No | Its comments |  |
| ` component_name ` | ` string ` | No | Its Component name, the name of its root component: what an assembly that links the design calls it; empty for none, then the file's name is used |  |
| ` keywords ` | ` string ` | No | Its keywords |  |
| ` subject ` | ` string ` | No | Its subject |  |
| ` title ` | ` string ` | No | Its title |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_design_summary",
    "keywords": "steel, wall",
    "title": "Bracket"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the design's summary and Component name; a field left out keeps its value, an empty text removes it. Result: changed, summary, component_name. Its reference: model_reference {\"command\": \"set_design_summary\"}.",
  "examples": [
    {
      "cmd": "set_design_summary",
      "keywords": "steel, wall",
      "title": "Bracket"
    }
  ],
  "properties": {
    "author": {
      "description": "Its author",
      "type": "string"
    },
    "cmd": {
      "const": "set_design_summary"
    },
    "comments": {
      "description": "Its comments",
      "type": "string"
    },
    "component_name": {
      "description": "Its Component name, the name of its root component: what an assembly that links the design calls it; empty for none, then the file's name is used",
      "type": "string"
    },
    "keywords": {
      "description": "Its keywords",
      "type": "string"
    },
    "subject": {
      "description": "Its subject",
      "type": "string"
    },
    "title": {
      "description": "Its title",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_design_summary",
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

Properties > Design properties

| Command | Fields | Result |
|---|---|---|
| `set_design_summary` | `title`, `subject`, `author`, `keywords`, `comments` (each optional: a field left out keeps its value; an empty or blank text removes the property), `component_name` (optional: the root component's name, as `rename_component` gives it, also in place of a formula; empty: the default again) | `changed` (how many changed), `summary` and `component_name` as the query's. A component name another component has refuses the whole command. One undo step, `Design Properties`; none when nothing changes. A user's text over an imported one keeps the import's value beside it (`edited` in `property_sets`) |
