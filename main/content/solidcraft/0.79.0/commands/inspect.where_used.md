{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.where_used",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.where_used.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.where_used.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.where_used.json)

## Input JSON Schema

List the designs that link a design, directly or through other designs, by reading the link information of every \`.sc\` design under a folder (no geometry is opened or evaluated). Nothing is changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The design to look for, as a path (\`.sc\`). A relative path is read from the app's working folder. | minLength: ` 1 `; maxLength: ` 4095 ` |
| ` root ` | ` string ` | Yes | The folder scanned recursively for designs that link it, inside the folders the caller may read. Symbolic links are not followed. At most 10000 designs, 20000 folders, 32 folder levels and 100000 links in all are read. | minLength: ` 1 `; maxLength: ` 4095 ` |
| ` max_depth ` | ` integer \| null ` | No | How many levels of parents to follow: 1 is the designs that link \`path\` themselves. Default 32. | default: ` null `; minimum: ` 1 `; maximum: ` 256 `; format: ` "uint32" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the designs that link a design, directly or through other designs, by reading the link\ninformation of every `.sc` design under a folder (no geometry is opened or evaluated). Nothing\nis changed.",
  "properties": {
    "max_depth": {
      "default": null,
      "description": "How many levels of parents to follow: 1 is the designs that link `path` themselves.\nDefault 32.",
      "format": "uint32",
      "maximum": 256,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    },
    "path": {
      "description": "The design to look for, as a path (`.sc`). A relative path is read from the app's working\nfolder.",
      "maxLength": 4095,
      "minLength": 1,
      "type": "string"
    },
    "root": {
      "description": "The folder scanned recursively for designs that link it, inside the folders the caller may\nread. Symbolic links are not followed. At most 10000 designs, 20000 folders, 32 folder\nlevels and 100000 links in all are read.",
      "maxLength": 4095,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "path",
    "root"
  ],
  "title": "WhereUsedParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.where\_used\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` order ` | ` array ` of (` string `) | Yes | The same designs, children before parents: updating them in this order brings each one up to date with the designs it links. Designs in a cycle come last. |  |
| ` parents ` | ` array ` of ([` WhereUsedParent `](#output-json-schema-type-whereusedparent)) | Yes | The designs that link it, nearest first (by depth, then path), each once however many chains lead to it. |  |
| ` path ` | ` string ` | Yes | The design asked about, as an absolute path. |  |
| ` root ` | ` string ` | Yes | The folder scanned, as an absolute path. |  |
| ` scanned ` | ` integer ` | Yes | How many designs were read. | minimum: ` 0 `; format: ` "uint" ` |
| ` truncated ` | ` boolean ` | Yes | A cap cut the scan short (designs, folders or folder levels): the list may be incomplete. |  |
| ` unreadable ` | ` array ` of ([` UnreadableDesign `](#output-json-schema-type-unreadabledesign)) | Yes | Designs that could not be read, at most 50 (\`unreadable\_count\` is all of them). |  |
| ` unreadable_count ` | ` integer ` | Yes | How many designs could not be read. | minimum: ` 0 `; format: ` "uint" ` |
| ` warnings ` | ` array ` of (` string `) | Yes | What the scan noticed: a cap reached, parents left out by \`max\_depth\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` order `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` parents `

- ` Array item ` — [` WhereUsedParent `](#output-json-schema-type-whereusedparent)

### Structure: ` unreadable `

- ` Array item ` — [` UnreadableDesign `](#output-json-schema-type-unreadabledesign)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type UnreadableDesign

` object `

A design under \`root\` that could not be read for its links.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why its links could not be read. |  |
| ` path ` | ` string ` | Yes | The design, as an absolute path. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type WhereUsedParent

` object `

A design that links the one asked about, directly or through others.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` depth ` | ` integer ` | Yes | 1 when it links \`path\` itself, 2 when it links a design of depth 1, and so on, by the shortest chain. | minimum: ` 0 `; format: ` "uint32" ` |
| ` path ` | ` string ` | Yes | The design, as an absolute path. |  |
| ` uses ` | ` array ` of (` string `) | Yes | The designs, \`path\` or others in this list, that it links directly. |  |
| ` cycle ` | ` boolean ` | No | It is in a cycle of links, or links a design that is: its place in \`order\` is not a real bottom-up one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "UnreadableDesign": {
      "description": "A design under `root` that could not be read for its links.",
      "properties": {
        "error": {
          "description": "Why its links could not be read.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The design, as an absolute path.",
          "type": "string"
        }
      },
      "required": [
        "path",
        "error"
      ],
      "type": "object"
    },
    "WhereUsedParent": {
      "description": "A design that links the one asked about, directly or through others.",
      "properties": {
        "cycle": {
          "description": "It is in a cycle of links, or links a design that is: its place in `order` is not a real\nbottom-up one.",
          "type": "boolean"
        },
        "depth": {
          "description": "1 when it links `path` itself, 2 when it links a design of depth 1, and so on, by the\nshortest chain.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The design, as an absolute path.",
          "type": "string"
        },
        "uses": {
          "description": "The designs, `path` or others in this list, that it links directly.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "depth",
        "uses"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.where_used` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "order": {
      "description": "The same designs, children before parents: updating them in this order brings each one up\nto date with the designs it links. Designs in a cycle come last.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "parents": {
      "description": "The designs that link it, nearest first (by depth, then path), each once however many\nchains lead to it.",
      "items": {
        "$ref": "#/$defs/WhereUsedParent"
      },
      "type": "array"
    },
    "path": {
      "description": "The design asked about, as an absolute path.",
      "type": "string"
    },
    "root": {
      "description": "The folder scanned, as an absolute path.",
      "type": "string"
    },
    "scanned": {
      "description": "How many designs were read.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "truncated": {
      "description": "A cap cut the scan short (designs, folders or folder levels): the list may be incomplete.",
      "type": "boolean"
    },
    "unreadable": {
      "description": "Designs that could not be read, at most 50 (`unreadable_count` is all of them).",
      "items": {
        "$ref": "#/$defs/UnreadableDesign"
      },
      "type": "array"
    },
    "unreadable_count": {
      "description": "How many designs could not be read.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "warnings": {
      "description": "What the scan noticed: a cap reached, parents left out by `max_depth`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "root",
    "parents",
    "order",
    "scanned",
    "truncated",
    "unreadable",
    "unreadable_count",
    "warnings"
  ],
  "title": "WhereUsedResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: the design to look for (.sc); root: a folder scanned recursively for .sc designs; max_depth?: levels of parents to follow, 1 to 256 (default 32; 1 is the designs that link `path` themselves) → parents [{path, depth, uses, cycle?}] (every design under root that links `path`, directly or through other designs, each once, nearest first), order (the same designs, children before parents, designs in or above a cycle last), scanned, truncated, unreadable, unreadable_count, warnings. Only the link information of each design is read (no geometry is opened or evaluated), inside the folders the caller may read; links are followed only to files the caller may reach, and symbolic links are not entered, nor are folders whose name starts with a dot. Only .sc (and legacy .solidcraft) designs are scanned, for their component links: a drawing's sources, plain .json designs and .scdwg drawings are not. At most 10000 designs (unreadable ones count), 20000 folders, 32 folder levels, 10000 links a design and 100000 links in all are read (truncated says a cap was reached); a relative path is read from the app's working folder
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "chain",
  "id": "inspect.where_used",
  "label": "Where Used",
  "panel": "",
  "params": "path: the design to look for (.sc); root: a folder scanned recursively for .sc designs; max_depth?: levels of parents to follow, 1 to 256 (default 32; 1 is the designs that link `path` themselves) → parents [{path, depth, uses, cycle?}] (every design under root that links `path`, directly or through other designs, each once, nearest first), order (the same designs, children before parents, designs in or above a cycle last), scanned, truncated, unreadable, unreadable_count, warnings. Only the link information of each design is read (no geometry is opened or evaluated), inside the folders the caller may read; links are followed only to files the caller may reach, and symbolic links are not entered, nor are folders whose name starts with a dot. Only .sc (and legacy .solidcraft) designs are scanned, for their component links: a drawing's sources, plain .json designs and .scdwg drawings are not. At most 10000 designs (unreadable ones count), 20000 folders, 32 folder levels, 10000 links a design and 100000 links in all are read (truncated says a cap was reached); a relative path is read from the app's working folder",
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
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
