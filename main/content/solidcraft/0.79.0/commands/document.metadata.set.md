{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "document.metadata.set",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/document.metadata.set.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/document.metadata.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/document.metadata.set.json)

## Input JSON Schema

Change design properties in one undo step: \`key\` and \`value\`, or \`values\` for several at once (all or nothing). A change that sets what is already there makes no undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | ` string \| null ` | No | The property to set: one of SolidCraft's keys (the ones \`document.metadata\`'s \`properties\` lists), which take text, or another tool's reverse-DNS key such as \`com.example.tool\`, which takes an object. \`bom\_type\` is a component's property and is refused here. Needs \`value\`; not with \`values\`. | default: ` null ` |
| ` value ` | ` not specified ` | No | The value for \`key\`: text for SolidCraft's keys, an object for another tool's. \`""\` or null removes the key. Required with \`key\`. | default: ` null ` |
| ` values ` | ` object \| null ` | No | Several properties at once, \`\{key: value, …\}\`, at most 256 keys, each as \`key\` and \`value\` take them. Not with \`key\`. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change design properties in one undo step: `key` and `value`, or `values` for several at\nonce (all or nothing). A change that sets what is already there makes no undo step.",
  "properties": {
    "key": {
      "default": null,
      "description": "The property to set: one of SolidCraft's keys (the ones `document.metadata`'s\n`properties` lists), which take text, or another tool's reverse-DNS key such as\n`com.example.tool`, which takes an object. `bom_type` is a component's property and is\nrefused here. Needs `value`; not with `values`.",
      "type": [
        "string",
        "null"
      ]
    },
    "value": {
      "default": null,
      "description": "The value for `key`: text for SolidCraft's keys, an object for another tool's. `\"\"` or\nnull removes the key. Required with `key`."
    },
    "values": {
      "additionalProperties": true,
      "default": null,
      "description": "Several properties at once, `{key: value, …}`, at most 256 keys, each as `key` and\n`value` take them. Not with `key`.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "title": "MetadataSetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`document.metadata.set\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes | The keys whose value changed, in key order. |  |
| ` metadata ` | ` object ` | Yes | The design's metadata object after the change. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `document.metadata.set` returns.",
  "properties": {
    "changed": {
      "description": "The keys whose value changed, in key order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "metadata": {
      "additionalProperties": true,
      "description": "The design's metadata object after the change.",
      "type": "object"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "metadata",
    "changed"
  ],
  "title": "MetadataSetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
key and value, or values: {key: value, …} (all or nothing, one undo step). SolidCraft's keys, the ones document.metadata's properties lists, take text ("" or null removes); cache_level takes 1..9, how hard every save of this design compresses its saved model (1 fastest, 9 smallest; null: the default); also_export takes a list of stl, 3mf and step, the files every save of this design also writes beside it with the same name (Also save as, per design; [] or null: none); part_number_expression takes a text expression the part number follows as parameters change ("'STRIP-' + number(k, 0)", or a text parameter's name; a part_number set as text ends it); another tool's data goes under its reverse-DNS key such as com.example.tool (an object; null removes) → metadata, changed: [keys]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "document.metadata.set",
  "label": "Change Design Properties",
  "panel": "",
  "params": "key and value, or values: {key: value, …} (all or nothing, one undo step). SolidCraft's keys, the ones document.metadata's properties lists, take text (\"\" or null removes); cache_level takes 1..9, how hard every save of this design compresses its saved model (1 fastest, 9 smallest; null: the default); also_export takes a list of stl, 3mf and step, the files every save of this design also writes beside it with the same name (Also save as, per design; [] or null: none); part_number_expression takes a text expression the part number follows as parameters change (\"'STRIP-' + number(k, 0)\", or a text parameter's name; a part_number set as text ends it); another tool's data goes under its reverse-DNS key such as com.example.tool (an object; null removes) → metadata, changed: [keys]",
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
