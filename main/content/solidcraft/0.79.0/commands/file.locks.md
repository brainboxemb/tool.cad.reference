{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.locks",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.locks.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.locks.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.locks.json)

## Input JSON Schema

List the design lock files in a folder, with who holds each and whether it still does. A lock is stale when the app that wrote it is gone: its process ended, its process id now belongs to another program, or it was not refreshed for three minutes. With \`prune\_stale: true\`, the stale ones are deleted; a live lock, and one that can't be judged (another computer's or user's), are never touched.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` folder ` | ` string ` | Yes | The folder to look in. Only the lock files directly in it are listed, not those of its subfolders. It must be a folder this caller may use. | minLength: ` 1 `; maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` prune_stale ` | ` boolean \| null ` | No | Delete the stale locks the listing finds. Default: false, which changes nothing. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the design lock files in a folder, with who holds each and whether it still does. A lock\nis stale when the app that wrote it is gone: its process ended, its process id now belongs to\nanother program, or it was not refreshed for three minutes. With `prune_stale: true`, the\nstale ones are deleted; a live lock, and one that can't be judged (another computer's or\nuser's), are never touched.",
  "properties": {
    "folder": {
      "description": "The folder to look in. Only the lock files directly in it are listed, not those of its\nsubfolders. It must be a folder this caller may use.",
      "maxLength": 4095,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "prune_stale": {
      "default": null,
      "description": "Delete the stale locks the listing finds. Default: false, which changes nothing.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "folder"
  ],
  "title": "FileLocksParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.locks\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` folder ` | ` string ` | Yes | The folder that was listed, as given. |  |
| ` locks ` | ` array ` of ([` LockEntry `](#output-json-schema-type-lockentry)) | Yes | The lock files found there, by path. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` pruned ` | ` integer \| null ` | No | How many stale locks were deleted; only when the call asked to (\`prune\_stale: true\`). | minimum: ` 0 `; format: ` "uint" ` |
| ` truncated ` | ` boolean ` | No | Whether more lock files were there than are listed. |  |


### Structure: ` locks `

- ` Array item ` — [` LockEntry `](#output-json-schema-type-lockentry)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type LockEntry

` object `

One lock file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design file it belongs to, by name (\`Bracket.sc\` for \`.~Bracket.sc.lock\`). |  |
| ` path ` | ` string ` | Yes | The lock file's path. |  |
| ` status ` | ` string ` | Yes | \`live\`: held by this app, or by a process seen running on this computer. \`stale\`: left behind, \`reason\` says why. \`unknown\`: fresh, but its owner can't be looked up from here (see \`note\`), so it counts as held and is never deleted. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | For a lock whose status is unknown, why it can't be judged. |  |
| ` owner ` | [` LockOwner `](#output-json-schema-type-lockowner) \| ` null ` | No | Who wrote the lock; absent when the file is not a readable lock. |  |
| ` prune_error ` | ` string \| null ` | No | Why a stale lock could not be deleted, when it could not. |  |
| ` pruned ` | ` boolean ` | No | True when this call deleted the lock (\`prune\_stale: true\`). |  |
| ` reason ` | ` string \| null ` | No | For a stale lock, why: \`expired\` (not refreshed for too long), \`dead\_process\` (its process is no longer running) or \`recycled\_pid\` (its process id now belongs to another program). |  |


#### Output JSON Schema type LockOwner

` object `

What a lock file says about the app that wrote it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` app ` | ` string ` | Yes | The SolidCraft version. |  |
| ` host ` | ` string ` | Yes | The computer's name. |  |
| ` opened ` | ` integer ` | Yes | When the design was opened (Unix seconds). | minimum: ` 0 `; format: ` "uint64" ` |
| ` pid ` | ` integer ` | Yes | The process id. | minimum: ` 0 `; format: ` "uint32" ` |
| ` refreshed ` | ` integer ` | Yes | When the lock was last written (Unix seconds). | minimum: ` 0 `; format: ` "uint64" ` |
| ` user ` | ` string ` | Yes | The user's name. |  |
| ` exe ` | ` string \| null ` | No | The program's name (\`solidcraft.exe\`); absent in a lock an older version wrote. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` started ` | ` integer \| null ` | No | When the process started (Unix seconds); absent in a lock an older version wrote, or where the system does not tell. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LockEntry": {
      "description": "One lock file.",
      "properties": {
        "design": {
          "description": "The design file it belongs to, by name (`Bracket.sc` for `.~Bracket.sc.lock`).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "note": {
          "description": "For a lock whose status is unknown, why it can't be judged.",
          "type": [
            "string",
            "null"
          ]
        },
        "owner": {
          "anyOf": [
            {
              "$ref": "#/$defs/LockOwner"
            },
            {
              "type": "null"
            }
          ],
          "description": "Who wrote the lock; absent when the file is not a readable lock."
        },
        "path": {
          "description": "The lock file's path.",
          "type": "string"
        },
        "prune_error": {
          "description": "Why a stale lock could not be deleted, when it could not.",
          "type": [
            "string",
            "null"
          ]
        },
        "pruned": {
          "description": "True when this call deleted the lock (`prune_stale: true`).",
          "type": "boolean"
        },
        "reason": {
          "description": "For a stale lock, why: `expired` (not refreshed for too long), `dead_process` (its process\nis no longer running) or `recycled_pid` (its process id now belongs to another program).",
          "type": [
            "string",
            "null"
          ]
        },
        "status": {
          "description": "`live`: held by this app, or by a process seen running on this computer. `stale`: left\nbehind, `reason` says why. `unknown`: fresh, but its owner can't be looked up from here (see\n`note`), so it counts as held and is never deleted.",
          "type": "string"
        }
      },
      "required": [
        "path",
        "design",
        "status"
      ],
      "type": "object"
    },
    "LockOwner": {
      "description": "What a lock file says about the app that wrote it.",
      "properties": {
        "app": {
          "description": "The SolidCraft version.",
          "type": "string"
        },
        "exe": {
          "description": "The program's name (`solidcraft.exe`); absent in a lock an older version wrote.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "host": {
          "description": "The computer's name.",
          "type": "string"
        },
        "opened": {
          "description": "When the design was opened (Unix seconds).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "pid": {
          "description": "The process id.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "refreshed": {
          "description": "When the lock was last written (Unix seconds).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "started": {
          "description": "When the process started (Unix seconds); absent in a lock an older version wrote, or where\nthe system does not tell.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "user": {
          "description": "The user's name.",
          "type": "string"
        }
      },
      "required": [
        "host",
        "user",
        "app",
        "pid",
        "opened",
        "refreshed"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.locks` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "folder": {
      "description": "The folder that was listed, as given.",
      "type": "string"
    },
    "locks": {
      "description": "The lock files found there, by path.",
      "items": {
        "$ref": "#/$defs/LockEntry"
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
    "pruned": {
      "description": "How many stale locks were deleted; only when the call asked to (`prune_stale: true`).",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "truncated": {
      "description": "Whether more lock files were there than are listed.",
      "type": "boolean"
    }
  },
  "required": [
    "folder",
    "locks"
  ],
  "title": "FileLocksResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
folder: path (the lock files directly in it, not in subfolders); prune_stale?: bool (default false; true deletes the stale locks only, never a live one or one that can't be judged) → locks: [{path, design, status: live|stale|unknown, reason? (expired|dead_process|recycled_pid), note?, owner?: {host, user, app, pid, exe?, started?, opened, refreshed}, pruned?, prune_error?}], truncated?, pruned? (a count, with prune_stale)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "file.locks",
  "label": "Design File Locks",
  "panel": "",
  "params": "folder: path (the lock files directly in it, not in subfolders); prune_stale?: bool (default false; true deletes the stale locks only, never a live one or one that can't be judged) → locks: [{path, design, status: live|stale|unknown, reason? (expired|dead_process|recycled_pid), note?, owner?: {host, user, app, pid, exe?, started?, opened, refreshed}, pruned?, prune_error?}], truncated?, pruned? (a count, with prune_stale)",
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
