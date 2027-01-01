{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.links",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.links.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.links.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.links.json)

## Input JSON Schema

List the linked components, or find the design file one component is made in.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | Only the design file this component, by id or name, is made in. A linked component gives its own link. A component that a linked design keeps inside it gives the file of the design it is linked to there, at any depth, or of the design that holds it when it is no link there; \`path\` is then relative to this design, and \`changed\` is null. Any other component gives no link. Default: every linked component. |  |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the linked components, or find the design file one component is made in.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "Only the design file this component, by id or name, is made in. A linked component gives\nits own link. A component that a linked design keeps inside it gives the file of the\ndesign it is linked to there, at any depth, or of the design that holds it when it is no\nlink there; `path` is then relative to this design, and `changed` is null. Any other\ncomponent gives no link. Default: every linked component."
    }
  },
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
    - ` flexible ` — ` array ` of (` integer `) (required in this object): Its occurrences that are flexible, by id: each moves by the design's joints, which are joints here too, on its own copy of the design's components. The others are rigid.
        - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
    - ` found ` — ` boolean \| null ` (required in this object): Whether the file is there; null when that can't be told.
    - ` importer ` — [` LinkSource `](#output-json-schema-type-linksource) \| ` null `: What read the linked file and would read it again: \`step\`, or an importer plugin. Left out for a linked design.
        - ` anyOf 1 ` — [` LinkSource `](#output-json-schema-type-linksource)
        - ` anyOf 2 ` — ` null `
    - ` name ` — ` string \| null ` (required in this object)
    - ` path ` — ` string ` (required in this object): The link as stored.
    - ` reason ` — ` string \| null `: What to show about it. Left out with \`state\`.
    - ` state ` — [` LinkState `](#output-json-schema-type-linkstate) \| ` null `: Why the file can't be reached: \`missing\`, \`unreadable\` or \`not\_allowed\`. Left out when it can be read.
        - ` anyOf 1 ` — [` LinkState `](#output-json-schema-type-linkstate)
        - ` anyOf 2 ` — ` null `
    - ` structure ` — ` boolean ` (required in this object): Whether the link keeps the design's own components as components inside this one.
- ` anyOf 2 ` — ` object `: The file is on a network location that is not allowed.
    - ` component ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` configuration ` — ` integer \| null `: Selected source configuration row id; absent when following the saved source state. minimum: ` 0 `; format: ` "uint64" `
    - ` file ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` found ` — ` boolean \| null ` (required in this object): Always null: it is not looked for.
    - ` host ` — ` string ` (required in this object): The network location.
    - ` importer ` — [` LinkSource `](#output-json-schema-type-linksource) \| ` null `: What read the linked file and would read it again: \`step\`, or an importer plugin. Left out for a linked design.
        - ` anyOf 1 ` — [` LinkSource `](#output-json-schema-type-linksource)
        - ` anyOf 2 ` — ` null `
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
    - ` importer ` — [` LinkSource `](#output-json-schema-type-linksource) \| ` null `: What read the linked file and would read it again: \`step\`, or an importer plugin. Left out for a linked design.
        - ` anyOf 1 ` — [` LinkSource `](#output-json-schema-type-linksource)
        - ` anyOf 2 ` — ` null `
    - ` name ` — ` string \| null ` (required in this object)
    - ` path ` — ` string ` (required in this object)
    - ` reason ` — ` string ` (required in this object)
    - ` state ` — [` LinkState `](#output-json-schema-type-linkstate) (required in this object): Always \`unreadable\`.

#### Output JSON Schema type LinkSource

` object `

The reader a linked file comes through, as \`component.links\` lists it: what Update Links asks to read the file again.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` format ` | ` string ` | Yes | \`step\` for the built-in STEP reader, else an importer plugin's \`plugin.entry\`. |  |
| ` available ` | ` boolean \| null ` | No | Plugin only: whether the plugin is installed and on, so Update Links can read the file again. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` installed_version ` | ` string \| null ` | No | Plugin only: the version installed now, when it differs from \`version\` or the plugin is off. |  |
| ` needs ` | ` string \| null ` | No | Plugin only, when it is not available: which plugin and version the link needs, and why it can't be used. The component keeps the bodies it has. |  |
| ` plugin ` | ` string \| null ` | No | The importer plugin's id; left out for a built-in reader. |  |
| ` version ` | ` string \| null ` | No | The version of the plugin that read the file last; left out for a built-in reader. |  |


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
            "flexible": {
              "description": "Its occurrences that are flexible, by id: each moves by the design's joints, which\nare joints here too, on its own copy of the design's components. The others are rigid.",
              "items": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "found": {
              "description": "Whether the file is there; null when that can't be told.",
              "type": [
                "boolean",
                "null"
              ]
            },
            "importer": {
              "anyOf": [
                {
                  "$ref": "#/$defs/LinkSource"
                },
                {
                  "type": "null"
                }
              ],
              "description": "What read the linked file and would read it again: `step`, or an importer plugin.\nLeft out for a linked design."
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
            },
            "structure": {
              "description": "Whether the link keeps the design's own components as components inside this one.",
              "type": "boolean"
            }
          },
          "required": [
            "component",
            "name",
            "path",
            "file",
            "found",
            "changed",
            "structure",
            "flexible"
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
            "importer": {
              "anyOf": [
                {
                  "$ref": "#/$defs/LinkSource"
                },
                {
                  "type": "null"
                }
              ],
              "description": "What read the linked file and would read it again: `step`, or an importer plugin.\nLeft out for a linked design."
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
            "importer": {
              "anyOf": [
                {
                  "$ref": "#/$defs/LinkSource"
                },
                {
                  "type": "null"
                }
              ],
              "description": "What read the linked file and would read it again: `step`, or an importer plugin.\nLeft out for a linked design."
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
    "LinkSource": {
      "description": "The reader a linked file comes through, as `component.links` lists it: what Update Links asks\nto read the file again.",
      "properties": {
        "available": {
          "description": "Plugin only: whether the plugin is installed and on, so Update Links can read the file again.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "`step` for the built-in STEP reader, else an importer plugin's `plugin.entry`.",
          "type": "string"
        },
        "installed_version": {
          "description": "Plugin only: the version installed now, when it differs from `version` or the plugin is off.",
          "type": [
            "string",
            "null"
          ]
        },
        "needs": {
          "description": "Plugin only, when it is not available: which plugin and version the link needs, and why it\ncan't be used. The component keeps the bodies it has.",
          "type": [
            "string",
            "null"
          ]
        },
        "plugin": {
          "description": "The importer plugin's id; left out for a built-in reader.",
          "type": [
            "string",
            "null"
          ]
        },
        "version": {
          "description": "The version of the plugin that read the file last; left out for a built-in reader.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "format"
      ],
      "type": "object"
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
component?: id or name (default: every linked component): only the design file this one is made in; for a component a linked design keeps, that is the file it is linked to there, at any depth, or else the design that holds it → linked components: component, name, path, importer? ({format, plugin?, version?}: `step`, `kicad` (a board SolidCraft read, with no plugin) or the importer plugin that read the file; for a plugin also available (it is installed and on), installed_version (when it differs or it can't be used) and needs (which plugin and version the link needs and why it can't be used)), configuration (selected row id, omitted when following the saved source state), file (resolved), found (null when the file is on a network location not allowed, or names a device: it is not looked for), changed (whether the file is no longer what this design last read: Update Links reads it again; null when not found or the link is older than this record), structure (whether the link keeps the linked design's components as components inside the linked one), flexible (its flexible occurrences, by id), then host (the network location); state (missing, unreadable, not_allowed: a network location not allowed or outside the folders this agent may use) and reason when the file can't be reached
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "chain",
  "id": "component.links",
  "label": "List Links",
  "panel": "",
  "params": "component?: id or name (default: every linked component): only the design file this one is made in; for a component a linked design keeps, that is the file it is linked to there, at any depth, or else the design that holds it → linked components: component, name, path, importer? ({format, plugin?, version?}: `step`, `kicad` (a board SolidCraft read, with no plugin) or the importer plugin that read the file; for a plugin also available (it is installed and on), installed_version (when it differs or it can't be used) and needs (which plugin and version the link needs and why it can't be used)), configuration (selected row id, omitted when following the saved source state), file (resolved), found (null when the file is on a network location not allowed, or names a device: it is not looked for), changed (whether the file is no longer what this design last read: Update Links reads it again; null when not found or the link is older than this record), structure (whether the link keeps the linked design's components as components inside the linked one), flexible (its flexible occurrences, by id), then host (the network location); state (missing, unreadable, not_allowed: a network location not allowed or outside the folders this agent may use) and reason when the file can't be reached",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | output: modified |
| 0.52.0 | metadata changed | unchanged |
| 0.50.0 | metadata changed | output: modified |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | output: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
