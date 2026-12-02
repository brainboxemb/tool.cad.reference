{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "inspect.where_used — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-inspect.where_used.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.where_used.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
