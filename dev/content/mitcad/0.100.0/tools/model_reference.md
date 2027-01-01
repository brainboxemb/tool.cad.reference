{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "model_reference",
  "type": "reference",
  "url": "/mitcad/0.100.0/tools/model_reference.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.100.0/tools/model_reference.json)

Look up the model API reference: commands, queries, feature definitions, values and units, identities. Give at most one of these: No arguments: the contents (the topics, each with its sections' headings) and the names of every query, command and feature type this server permits. topic: a topic's title from the contents ("Sheet metal"): its sections' headings with their subsections' headings. section: a heading or a name it lists ("Values", "split\_body", "Sketch commands"). feature: a feature type's section with an example definition. Both come in brief: the fields and tables without nested details. query, command: its entry, its table rows or the section that describes it in prose (section, path); a command also its JSON Schema (schema) where one exists, with this server's restrictions. search: the sections and excerpts that contain a text. guide (how to model well in MitCad rather than what exists): "index" lists the topics with when to read each, as the contents' guides do; read the topic that fits the task; "bug-reporting" after an unexpected result. Size: extended: true gives the whole text (for a query or a command also what other sections say of it). brief: true says an answer was shortened on purpose; truncated: true that it was cut for size (at most 64 kB): pass its next\_offset as offset for the rest. Resources: mitcad://reference/commands is the whole reference (about 1 MB), and mitcad://guide/\<id\> each guide. Pictures: to see what a document looks like, model\_render draws it (PNG).

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | No | A command's name (its cmd), e.g. "add\_feature" or "sketch.add\_line": its entry, and its JSON Schema where one exists | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` extended ` | ` boolean ` | No | With section or feature: the whole text instead of the brief one (nested details, every example, the subsections' texts); with query or command: its entry and what other sections of the reference say of it | default: ` false ` |
| ` feature ` | ` string ` | No | A feature type (a definition's type), e.g. "extrude" or "construction\_plane" | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` guide ` | ` string ` | No | A guide on how to model well here: "index" (the topics, with when to read each) or a topic's id, e.g. "principles", or "bug-reporting" for a report of an unexpected result | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` offset ` | ` integer ` | No | Where a truncated answer continues: its next\_offset | minimum: ` 0 ` |
| ` query ` | ` string ` | No | A query's name, e.g. "bodies" or "faces" | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` search ` | ` string ` | No | A text to find in any case, e.g. "bbox" | minLength: ` 2 `; maxLength: ` 1024 ` |
| ` section ` | ` string ` | No | A section's or a subsection's heading, a name its heading lists, or its path as search gives it, whole or its last parts, also after its topic's title, e.g. "Values", "split\_body", "BUILD: profile assemblies \> Commands" or "Solid features \> Commands" | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` topic ` | ` string ` | No | A topic's title as the contents list it, e.g. "Sheet metal": the headings of its sections and their subsections | minLength: ` 1 `; maxLength: ` 1024 ` |


### Exact MCP inputSchema

```json
{
  "additionalProperties": false,
  "properties": {
    "command": {
      "description": "A command's name (its cmd), e.g. \"add_feature\" or \"sketch.add_line\": its entry, and its JSON Schema where one exists",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "extended": {
      "default": false,
      "description": "With section or feature: the whole text instead of the brief one (nested details, every example, the subsections' texts); with query or command: its entry and what other sections of the reference say of it",
      "type": "boolean"
    },
    "feature": {
      "description": "A feature type (a definition's type), e.g. \"extrude\" or \"construction_plane\"",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "guide": {
      "description": "A guide on how to model well here: \"index\" (the topics, with when to read each) or a topic's id, e.g. \"principles\", or \"bug-reporting\" for a report of an unexpected result",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "offset": {
      "description": "Where a truncated answer continues: its next_offset",
      "minimum": 0,
      "type": "integer"
    },
    "query": {
      "description": "A query's name, e.g. \"bodies\" or \"faces\"",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "search": {
      "description": "A text to find in any case, e.g. \"bbox\"",
      "maxLength": 1024,
      "minLength": 2,
      "type": "string"
    },
    "section": {
      "description": "A section's or a subsection's heading, a name its heading lists, or its path as search gives it, whole or its last parts, also after its topic's title, e.g. \"Values\", \"split_body\", \"BUILD: profile assemblies > Commands\" or \"Solid features > Commands\"",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "topic": {
      "description": "A topic's title as the contents list it, e.g. \"Sheet metal\": the headings of its sections and their subsections",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.
