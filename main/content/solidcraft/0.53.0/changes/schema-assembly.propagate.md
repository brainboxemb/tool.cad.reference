{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "assembly.propagate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-assembly.propagate.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.propagate.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
