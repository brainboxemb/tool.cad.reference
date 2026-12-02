{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "file.locks — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-file.locks.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/file.locks.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
