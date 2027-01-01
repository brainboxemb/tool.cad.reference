{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_annotation_scale",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_annotation_scale.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_annotation_scale.json)

2D drafting \> Annotation scaling \> \`drafting\_annotation\_scale\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_annotation_scale.json)

## Native command JSON Schema

Sets a drawing's current annotation scale ($CANNOSCALE, mitcad#4901) in one undo step: a scale of its scale list, by name or ratio. New text, dimensions, leaders, hatches and block references of an annotative style or block take it, and the model space's own view shows their representations at it. Result: drawing, scales, current, own\_list. Its reference: model\_reference \{"command": "drafting\_annotation\_scale"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_annotation_scale" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` scale ` | ` string ` | Yes | A scale of the list, by name or ratio (1:50) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_annotation_scale",
    "drawing": "D1",
    "scale": "1:50"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a drawing's current annotation scale ($CANNOSCALE, mitcad#4901) in one undo step: a scale of its scale list, by name or ratio. New text, dimensions, leaders, hatches and block references of an annotative style or block take it, and the model space's own view shows their representations at it. Result: drawing, scales, current, own_list. Its reference: model_reference {\"command\": \"drafting_annotation_scale\"}.",
  "examples": [
    {
      "cmd": "drafting_annotation_scale",
      "drawing": "D1",
      "scale": "1:50"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_annotation_scale"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "scale": {
      "description": "A scale of the list, by name or ratio (1:50)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "scale"
  ],
  "title": "drafting_annotation_scale",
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

#### `drafting_annotation_scale`

```json
{"cmd": "drafting_annotation_scale", "drawing": "D1", "scale": "1:50"}
```

- Sets `$CANNOSCALE` to a scale of the list, by name or ratio; refused
  for one the list lacks. One undo step. Answer: `drawing`, `scales`,
  `current`, `own_list` (as `drafting_scales`).


#### 2D drafting > Annotation scaling > `drafting_scale_list`

- `reset`: the standard list of the drawing's measurement back first (a
  file's scale of the same name keeps its `SCALE` object; the others'
  go); `add`: scales typed `1:25` or `3/8" = 1'-0"`, refused for a name
  the list has; `remove`: scales by name, refused for the current scale
  and the last one. Objects keep their representations of a scale
  taken out. One undo step. Answer as `drafting_annotation_scale`.
