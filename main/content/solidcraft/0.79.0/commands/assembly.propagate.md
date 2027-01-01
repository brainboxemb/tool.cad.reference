{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "assembly.propagate",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/assembly.propagate.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/assembly.propagate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/assembly.propagate.json)

## Input JSON Schema

Bring every design above a changed design up to date, children before parents: each design that links it, directly or not, is opened on its own (the open design is not touched), its links updated as \`component.update\_links\` does, and saved. With \`dry\_run\` (the default) each design is opened in memory and nothing is written to the designs: it reports what updating its links would do (what changes, joints that stop solving, features that would fail), each design read as it is on disk. A design above one that failed or was skipped is not updated.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The design that changed, as a path (\`.sc\`). A relative path is read from the app's working folder. | minLength: ` 1 `; maxLength: ` 4095 ` |
| ` root ` | ` string ` | Yes | The folder scanned recursively for the designs above it, as \`inspect.where\_used\` reads it: inside the folders the caller may read and write. | minLength: ` 1 `; maxLength: ` 4095 ` |
| ` dry_run ` | ` boolean \| null ` | No | Open and evaluate every design, report what a real run would find, and write nothing to the designs. Each parent is evaluated against its children as they are on disk, not as the run would update them, so above the first level the \`updated\` lists can be shorter than a real run's. Default true: give false to update and save the designs. | default: ` null ` |
| ` max_depth ` | ` integer \| null ` | No | How many levels of parents to follow: 1 is the designs that link \`path\` themselves. Default 32. | default: ` null `; minimum: ` 1 `; maximum: ` 256 `; format: ` "uint32" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Bring every design above a changed design up to date, children before parents: each design\nthat links it, directly or not, is opened on its own (the open design is not touched), its\nlinks updated as `component.update_links` does, and saved. With `dry_run` (the default) each\ndesign is opened in memory and nothing is written to the designs: it reports what updating its\nlinks would do (what changes, joints that stop solving, features that would fail), each design\nread as it is on disk. A design above one that failed or was skipped is not updated.",
  "properties": {
    "dry_run": {
      "default": null,
      "description": "Open and evaluate every design, report what a real run would find, and write nothing to\nthe designs. Each parent is evaluated against its children as they are on disk, not as\nthe run would update them, so above the first level the `updated` lists can be shorter\nthan a real run's. Default true: give false to update and save the designs.",
      "type": [
        "boolean",
        "null"
      ]
    },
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
      "description": "The design that changed, as a path (`.sc`). A relative path is read from the app's working\nfolder.",
      "maxLength": 4095,
      "minLength": 1,
      "type": "string"
    },
    "root": {
      "description": "The folder scanned recursively for the designs above it, as `inspect.where_used` reads\nit: inside the folders the caller may read and write.",
      "maxLength": 4095,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "path",
    "root"
  ],
  "title": "PropagateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assembly.propagate\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direct ` | ` integer ` | Yes | How many designs link it directly. | minimum: ` 0 `; format: ` "uint" ` |
| ` dry_run ` | ` boolean ` | Yes | Nothing was written. |  |
| ` path ` | ` string ` | Yes | The design that changed, as an absolute path. |  |
| ` problems ` | ` integer ` | Yes | How many failed or were skipped. | minimum: ` 0 `; format: ` "uint" ` |
| ` root ` | ` string ` | Yes | The folder scanned, as an absolute path. |  |
| ` saved ` | ` integer ` | Yes | How many were saved. | minimum: ` 0 `; format: ` "uint" ` |
| ` scanned ` | ` integer ` | Yes | How many designs were read for their links. | minimum: ` 0 `; format: ` "uint" ` |
| ` steps ` | ` array ` of ([` PropagateStep `](#output-json-schema-type-propagatestep)) | Yes | The designs above it, children before parents. |  |
| ` transitive ` | ` integer ` | Yes | How many link it only through others. | minimum: ` 0 `; format: ` "uint" ` |
| ` truncated ` | ` boolean ` | Yes | A cap cut the scan short: the list may be incomplete. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the scan and the updates noticed. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` unreadable ` | ` array ` of ([` UnreadableDesign `](#output-json-schema-type-unreadabledesign)) | No | Designs under \`root\` whose links could not be read, at most 50 (\`unreadable\_count\` is all of them): one of them may link the changed design, so it may be missing from \`steps\`. Left out when there are none. |  |
| ` unreadable_count ` | ` integer ` | No | How many designs could not be read. Left out when 0. | minimum: ` 0 `; format: ` "uint" ` |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` steps `

- ` Array item ` — [` PropagateStep `](#output-json-schema-type-propagatestep)

### Structure: ` unreadable `

- ` Array item ` — [` UnreadableDesign `](#output-json-schema-type-unreadabledesign)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type PropagateStep

` object `

One design \`assembly.propagate\` plans or updates.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` depth ` | ` integer ` | Yes | Levels above the changed design (see \`inspect.where\_used\`). | minimum: ` 0 `; format: ` "uint32" ` |
| ` path ` | ` string ` | Yes | The design, as an absolute path. |  |
| ` saved ` | ` boolean ` | Yes | The design was written. An \`unchanged\` design is written only when updating its links still changed what it records of them. |  |
| ` status ` | ` string ` | Yes | \`planned\` (a dry run: \`updated\`, \`unchanged\` and \`warnings\` say what a real run would do), \`updated\` (a linked component's bodies changed and it was saved), \`unchanged\` (its links were already current), \`failed\` (see \`error\`) or \`skipped\` (it was not touched, see \`error\`: it is open elsewhere, or a design it links failed or was skipped). |  |
| ` unchanged ` | ` array ` of (` string `) | Yes | The linked components read whose bodies did not change, by name. |  |
| ` updated ` | ` array ` of (` string `) | Yes | The linked components whose bodies changed, by name. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What updating the links noticed: joints that no longer solve, features that fail, a link that could not be read. |  |
| ` error ` | ` string \| null ` | No | Why it failed or was skipped. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UnreadableDesign

` object `

A design under \`root\` that could not be read for its links.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why its links could not be read. |  |
| ` path ` | ` string ` | Yes | The design, as an absolute path. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PropagateStep": {
      "description": "One design `assembly.propagate` plans or updates.",
      "properties": {
        "depth": {
          "description": "Levels above the changed design (see `inspect.where_used`).",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "error": {
          "description": "Why it failed or was skipped.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The design, as an absolute path.",
          "type": "string"
        },
        "saved": {
          "description": "The design was written. An `unchanged` design is written only when updating its links\nstill changed what it records of them.",
          "type": "boolean"
        },
        "status": {
          "description": "`planned` (a dry run: `updated`, `unchanged` and `warnings` say what a real run would do),\n`updated` (a linked component's bodies changed and it was saved), `unchanged` (its links\nwere already current), `failed` (see `error`) or `skipped` (it was not touched, see\n`error`: it is open elsewhere, or a design it links failed or was skipped).",
          "type": "string"
        },
        "unchanged": {
          "description": "The linked components read whose bodies did not change, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "updated": {
          "description": "The linked components whose bodies changed, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "warnings": {
          "description": "What updating the links noticed: joints that no longer solve, features that fail, a link\nthat could not be read.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "depth",
        "status",
        "updated",
        "unchanged",
        "warnings",
        "saved"
      ],
      "type": "object"
    },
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `assembly.propagate` returns.",
  "properties": {
    "direct": {
      "description": "How many designs link it directly.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "dry_run": {
      "description": "Nothing was written.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The design that changed, as an absolute path.",
      "type": "string"
    },
    "problems": {
      "description": "How many failed or were skipped.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "root": {
      "description": "The folder scanned, as an absolute path.",
      "type": "string"
    },
    "saved": {
      "description": "How many were saved.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "scanned": {
      "description": "How many designs were read for their links.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "steps": {
      "description": "The designs above it, children before parents.",
      "items": {
        "$ref": "#/$defs/PropagateStep"
      },
      "type": "array"
    },
    "transitive": {
      "description": "How many link it only through others.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "truncated": {
      "description": "A cap cut the scan short: the list may be incomplete.",
      "type": "boolean"
    },
    "unreadable": {
      "description": "Designs under `root` whose links could not be read, at most 50 (`unreadable_count` is all\nof them): one of them may link the changed design, so it may be missing from `steps`.\nLeft out when there are none.",
      "items": {
        "$ref": "#/$defs/UnreadableDesign"
      },
      "type": "array"
    },
    "unreadable_count": {
      "description": "How many designs could not be read. Left out when 0.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "warnings": {
      "description": "What the scan and the updates noticed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "root",
    "dry_run",
    "steps",
    "direct",
    "transitive",
    "saved",
    "problems",
    "scanned",
    "truncated",
    "warnings"
  ],
  "title": "PropagateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: the design that changed (.sc); root: a folder scanned recursively for the designs above it (see inspect.where_used); dry_run?: bool (default true: evaluate each update in memory, report what it would do and write nothing); max_depth?: levels of parents, 1 to 256 (default 32) → steps [{path, depth, status, updated, unchanged, warnings, saved, error?}] in bottom-up order (children before parents, each design once), direct, transitive, saved, problems, scanned, truncated, unreadable?, unreadable_count? (designs under root whose links could not be read, so a parent may be missing; left out when none), warnings. Without dry_run each design above `path` is opened on its own, its links updated as component.update_links does (so a design is read after the designs it links were saved), and saved; the design open in this session is not replaced or changed, and is skipped (status skipped) when it is one of them, as is a design another tab or app has open or one a newer SolidCraft saved, or one with a link an importer plugin reads (its code runs only with the user's go: use component.update_links in the app). A dry run opens each design in a session of its own and shows its steps as a real run would find them (status planned, or failed or skipped with the reason; warnings carry joint conflicts and features that would fail), each design read as it is on disk. A design with a link it cannot read, or whose update makes a feature fail that did not fail before, is not saved and is named in steps (status failed); the designs that link a failed or skipped design are not updated either (status skipped, named in a warning), the others go on. A signed design loses its signature's coverage when saved (a warning says so). A cancelled run may already have saved the first designs in bottom-up order: a dry run shows what is left. The folders must be allowed for writing as well as reading
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "update",
  "id": "assembly.propagate",
  "label": "Propagate Changes",
  "panel": "",
  "params": "path: the design that changed (.sc); root: a folder scanned recursively for the designs above it (see inspect.where_used); dry_run?: bool (default true: evaluate each update in memory, report what it would do and write nothing); max_depth?: levels of parents, 1 to 256 (default 32) → steps [{path, depth, status, updated, unchanged, warnings, saved, error?}] in bottom-up order (children before parents, each design once), direct, transitive, saved, problems, scanned, truncated, unreadable?, unreadable_count? (designs under root whose links could not be read, so a parent may be missing; left out when none), warnings. Without dry_run each design above `path` is opened on its own, its links updated as component.update_links does (so a design is read after the designs it links were saved), and saved; the design open in this session is not replaced or changed, and is skipped (status skipped) when it is one of them, as is a design another tab or app has open or one a newer SolidCraft saved, or one with a link an importer plugin reads (its code runs only with the user's go: use component.update_links in the app). A dry run opens each design in a session of its own and shows its steps as a real run would find them (status planned, or failed or skipped with the reason; warnings carry joint conflicts and features that would fail), each design read as it is on disk. A design with a link it cannot read, or whose update makes a feature fail that did not fail before, is not saved and is named in steps (status failed); the designs that link a failed or skipped design are not updated either (status skipped, named in a warning), the others go on. A signed design loses its signature's coverage when saved (a warning says so). A cancelled run may already have saved the first designs in bottom-up order: a dry run shows what is left. The folders must be allowed for writing as well as reading",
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
