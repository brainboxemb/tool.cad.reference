{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "reattach_feature",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/reattach_feature.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/reattach_feature.json)

Update Link's preview and Re-attach

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/reattach_feature.json)

## Native command JSON Schema

Re-attach: a feature (a joint, a constraint, any feature) whose faces a linked design read again could not find takes the faces proposed for them (the reattach\_proposal query), everything else of it kept, one undo step; refused when none of its faces has a proposal. Result: uid. Its reference: model\_reference \{"command": "reattach\_feature"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reattach_feature" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The feature to re-attach | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "reattach_feature",
    "uid": "F12"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Re-attach: a feature (a joint, a constraint, any feature) whose faces a linked design read again could not find takes the faces proposed for them (the reattach_proposal query), everything else of it kept, one undo step; refused when none of its faces has a proposal. Result: uid. Its reference: model_reference {\"command\": \"reattach_feature\"}.",
  "examples": [
    {
      "cmd": "reattach_feature",
      "uid": "F12"
    }
  ],
  "properties": {
    "cmd": {
      "const": "reattach_feature"
    },
    "uid": {
      "description": "The feature to re-attach",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "reattach_feature",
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

Update Link's preview and Re-attach

| Command | Fields | Result |
|---|---|---|
| `reattach_feature` | `uid` (a feature) | puts the proposed faces into the feature's definition, everything else of it (its parameters, offsets, limits) as it was; one undo step `Re-attach <name>`. Refused with nothing changed when none of its faces has a proposal ("Joint1 uses no geometry of a linked design that another was proposed for; pick it again in its panel") |

## Update Link's preview and Re-attach

**Re-attach.** A face gone with a proposal
([Linked faces followed on a
reread](#linked-faces-followed-on-a-reread)) is put
into what used it only when asked:

```json
{"query": "reattach_proposal", "pick": {"occurrence": "Brace:1", "geometry": "F3:replaced(F3:import(4))"}}
{"cmd": "reattach_feature", "uid": "F12"}
```

A drawing's annotation takes its new pick through
`edit_drawing_annotation`'s `picks`, its format, tolerance, place and
texts kept.
