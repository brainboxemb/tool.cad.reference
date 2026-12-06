{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "sketch3d.include",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/sketch3d.include.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/sketch3d.include.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\` \> Linked references of 3D sketches

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/sketch3d.include.json)

## Native command JSON Schema

Makes (or reuses) a source curve's reference curve. Its reference: model\_reference \{"command": "sketch3d.include"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.include" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` source ` | ` string \| object ` | Yes | The source curve: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |
| ` projected ` | ` boolean ` | No | Projected onto the sketch's plane | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.include",
    "sketch": "F2",
    "source": {
      "curve": "c3",
      "sketch": "F1"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes (or reuses) a source curve's reference curve. Its reference: model_reference {\"command\": \"sketch3d.include\"}.",
  "examples": [
    {
      "cmd": "sketch3d.include",
      "sketch": "F2",
      "source": {
        "curve": "c3",
        "sketch": "F1"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.include"
    },
    "projected": {
      "default": false,
      "description": "Projected onto the sketch's plane",
      "type": "boolean"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "source": {
      "description": "The source curve: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "source"
  ],
  "title": "sketch3d.include",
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

3D sketches: `spatial_sketch` and `sketch3d` > Linked references of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.include` | `source` (a curve), `projected` | `made` the reference curve, `reused` (true when the sketch had it); undo step `Include in 3DSketch1` (`Project ...` when projected) |
