{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "component.links",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/component.links.html"
}

[Registry JSON](../../../../solidcraft/0.49.0/commands/component.links.json) · [Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/component.links.json)

## Input JSON Schema

\`component.links\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`component.links` takes no parameters.",
  "title": "LinksParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.links\` returns: every linked component and whether its file is there.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` links ` | ` array ` of ([` LinkInfo `](#output-json-schema-type-linkinfo)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` links `

- ` Array item ` — [` LinkInfo `](#output-json-schema-type-linkinfo)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type LinkInfo

` object ` \| ` object ` \| ` object `

One linked component. A file that is looked for has \`found\` and \`changed\`, and a \`state\` and a \`reason\` when it can't be reached; a refused one is not looked for and has \`found\` null, a \`state\` and a \`reason\`.

- ` anyOf 1 ` — ` object `: The file was looked for.
    - ` changed ` — ` boolean \| null ` (required in this object): Whether the file is no longer what this design last read (\`component.update\_links\` reads it again); null when it is not found or the link is older than this record. True also for a link that has no bodies yet: the design was saved without them and has not read the file since it opened.
    - ` component ` — ` integer ` (required in this object): The component, by id. minimum: ` 0 `; format: ` "uint64" `
    - ` configuration ` — ` integer \| null `: Selected source configuration row id; absent when following the saved source state. minimum: ` 0 `; format: ` "uint64" `
    - ` file ` — ` string ` (required in this object): The file it resolves to.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` found ` — ` boolean \| null ` (required in this object): Whether the file is there; null when that can't be told.
    - ` name ` — ` string \| null ` (required in this object)
    - ` path ` — ` string ` (required in this object): The link as stored.
    - ` reason ` — ` string \| null `: What to show about it. Left out with \`state\`.
    - ` state ` — [` LinkState `](#output-json-schema-type-linkstate) \| ` null `: Why the file can't be reached: \`missing\`, \`unreadable\` or \`not\_allowed\`. Left out when it can be read.
        - ` anyOf 1 ` — [` LinkState `](#output-json-schema-type-linkstate)
        - ` anyOf 2 ` — ` null `
- ` anyOf 2 ` — ` object `: The file is on a network location that is not allowed.
    - ` component ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` configuration ` — ` integer \| null `: Selected source configuration row id; absent when following the saved source state. minimum: ` 0 `; format: ` "uint64" `
    - ` file ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` found ` — ` boolean \| null ` (required in this object): Always null: it is not looked for.
    - ` host ` — ` string ` (required in this object): The network location.
    - ` name ` — ` string \| null ` (required in this object)
    - ` path ` — ` string ` (required in this object)
    - ` reason ` — ` string ` (required in this object)
    - ` state ` — [` LinkState `](#output-json-schema-type-linkstate) (required in this object): Always \`not\_allowed\`.
- ` anyOf 3 ` — ` object `: The path names a device.
    - ` component ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` configuration ` — ` integer \| null `: Selected source configuration row id; absent when following the saved source state. minimum: ` 0 `; format: ` "uint64" `
    - ` file ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` found ` — ` boolean \| null ` (required in this object): Always null: it is not looked for.
    - ` name ` — ` string \| null ` (required in this object)
    - ` path ` — ` string ` (required in this object)
    - ` reason ` — ` string ` (required in this object)
    - ` state ` — [` LinkState `](#output-json-schema-type-linkstate) (required in this object): Always \`unreadable\`.

#### Output JSON Schema type LinkState

` "up_to_date" ` \| ` "out_of_date" ` \| ` "missing" ` \| ` "unreadable" ` \| ` "not_allowed" `

Where a link stands against its file: the one set of state words every kind of link reports. Reading tells \[\`LinkState::Missing\`\], \[\`LinkState::Unreadable\`\] and \[\`LinkState::NotAllowed\`\] apart; whether a design that was read is \[\`LinkState::UpToDate\`\] or \[\`LinkState::OutOfDate\`\] is the link's own comparison. A design a newer SolidCraft saved is not a state of its own: it opens, and its \`newer\_file\` says what this build couldn't read (#12166).

- ` oneOf 1 ` — ` "up_to_date" `: The file holds what the link last took from it.
- ` oneOf 2 ` — ` "out_of_date" `: The file changed since the link last took from it.
- ` oneOf 3 ` — ` "missing" `: There is no file at the link's path.
- ` oneOf 4 ` — ` "unreadable" `: The file is there but isn't a design this build can read, or the path names a device.
- ` oneOf 5 ` — ` "not_allowed" `: The file is on a network location that is not allowed, or outside the folders this agent may use.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "LinkInfo": {
      "anyOf": [
        {
          "description": "The file was looked for.",
          "properties": {
            "changed": {
              "description": "Whether the file is no longer what this design last read (`component.update_links`\nreads it again); null when it is not found or the link is older than this record.\nTrue also for a link that has no bodies yet: the design was saved without them and\nhas not read the file since it opened.",
              "type": [
                "boolean",
                "null"
              ]
            },
            "component": {
              "description": "The component, by id.",
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "configuration": {
              "description": "Selected source configuration row id; absent when following the saved source state.",
              "format": "uint64",
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "file": {
              "description": "The file it resolves to.",
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "found": {
              "description": "Whether the file is there; null when that can't be told.",
              "type": [
                "boolean",
                "null"
              ]
            },
            "name": {
              "type": [
                "string",
                "null"
              ]
            },
            "path": {
              "description": "The link as stored.",
              "type": "string"
            },
            "reason": {
              "description": "What to show about it. Left out with `state`.",
              "type": [
                "string",
                "null"
              ]
            },
            "state": {
              "anyOf": [
                {
                  "$ref": "#/$defs/LinkState"
                },
                {
                  "type": "null"
                }
              ],
              "description": "Why the file can't be reached: `missing`, `unreadable` or `not_allowed`. Left out\nwhen it can be read."
            }
          },
          "required": [
            "component",
            "name",
            "path",
            "file",
            "found",
            "changed"
          ],
          "type": "object"
        },
        {
          "description": "The file is on a network location that is not allowed.",
          "properties": {
            "component": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "configuration": {
              "description": "Selected source configuration row id; absent when following the saved source state.",
              "format": "uint64",
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "file": {
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "found": {
              "description": "Always null: it is not looked for.",
              "type": [
                "boolean",
                "null"
              ]
            },
            "host": {
              "description": "The network location.",
              "type": "string"
            },
            "name": {
              "type": [
                "string",
                "null"
              ]
            },
            "path": {
              "type": "string"
            },
            "reason": {
              "type": "string"
            },
            "state": {
              "$ref": "#/$defs/LinkState",
              "description": "Always `not_allowed`."
            }
          },
          "required": [
            "component",
            "name",
            "path",
            "file",
            "found",
            "host",
            "state",
            "reason"
          ],
          "type": "object"
        },
        {
          "description": "The path names a device.",
          "properties": {
            "component": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "configuration": {
              "description": "Selected source configuration row id; absent when following the saved source state.",
              "format": "uint64",
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "file": {
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "found": {
              "description": "Always null: it is not looked for.",
              "type": [
                "boolean",
                "null"
              ]
            },
            "name": {
              "type": [
                "string",
                "null"
              ]
            },
            "path": {
              "type": "string"
            },
            "reason": {
              "type": "string"
            },
            "state": {
              "$ref": "#/$defs/LinkState",
              "description": "Always `unreadable`."
            }
          },
          "required": [
            "component",
            "name",
            "path",
            "file",
            "found",
            "state",
            "reason"
          ],
          "type": "object"
        }
      ],
      "description": "One linked component. A file that is looked for has `found` and `changed`, and a `state` and\na `reason` when it can't be reached; a refused one is not looked for and has `found` null, a\n`state` and a `reason`."
    },
    "LinkState": {
      "description": "Where a link stands against its file: the one set of state words every kind of link reports.\nReading tells [`LinkState::Missing`], [`LinkState::Unreadable`] and [`LinkState::NotAllowed`]\napart; whether a design that was read is [`LinkState::UpToDate`] or [`LinkState::OutOfDate`]\nis the link's own comparison. A design a newer SolidCraft saved is not a state of its own: it\nopens, and its `newer_file` says what this build couldn't read (#12166).",
      "oneOf": [
        {
          "const": "up_to_date",
          "description": "The file holds what the link last took from it.",
          "type": "string"
        },
        {
          "const": "out_of_date",
          "description": "The file changed since the link last took from it.",
          "type": "string"
        },
        {
          "const": "missing",
          "description": "There is no file at the link's path.",
          "type": "string"
        },
        {
          "const": "unreadable",
          "description": "The file is there but isn't a design this build can read, or the path names a device.",
          "type": "string"
        },
        {
          "const": "not_allowed",
          "description": "The file is on a network location that is not allowed, or outside the folders this agent\nmay use.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.links` returns: every linked component and whether its file is there.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "links": {
      "items": {
        "$ref": "#/$defs/LinkInfo"
      },
      "type": "array"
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
    "links"
  ],
  "title": "LinksResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ linked components: component, name, path, configuration (selected row id, omitted when following the saved source state), file (resolved), found (null when the file is on a network location not allowed, or names a device: it is not looked for), changed (whether the file is no longer what this design last read: Update Links reads it again; null when not found or the link is older than this record), then host (the network location); state (missing, unreadable, not_allowed: a network location not allowed or outside the folders this agent may use) and reason when the file can't be reached
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "chain",
  "id": "component.links",
  "label": "List Links",
  "panel": "",
  "params": "→ linked components: component, name, path, configuration (selected row id, omitted when following the saved source state), file (resolved), found (null when the file is on a network location not allowed, or names a device: it is not looked for), changed (whether the file is no longer what this design last read: Update Links reads it again; null when not found or the link is older than this record), then host (the network location); state (missing, unreadable, not_allowed: a network location not allowed or outside the folders this agent may use) and reason when the file can't be reached",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/component.links.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/component.links.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.links.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.links.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.links.md) | metadata changed | output: modified |
| [0.52.0](../../0.52.0/commands/component.links.md) | metadata changed | unchanged |
| [0.50.0](../../0.50.0/commands/component.links.md) | metadata changed | output: modified |
| 0.49.0 (current) | unchanged | output: modified |
| [0.48.1](../../0.48.1/commands/component.links.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.links.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.links.md) | metadata changed | output: modified |
| [0.42.0](../../0.42.0/commands/component.links.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
