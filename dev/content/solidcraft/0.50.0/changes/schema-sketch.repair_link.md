{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.repair_link — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.repair_link.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.repair_link.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "RepairLinkId": {
        "description": "The id of the link to repair.",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Point a link of the sketch being edited at a new source. Its curves and points keep their\nids, and the constraints on them, where the new geometry has the same shape.",
    "properties": {
      "body": {
        "default": null,
        "description": "The body whose placement a pick is read in (read by the engine's frame mapping, before\nthe command runs). Usually given inside `ref` instead.",
        "type": [
          "string",
          "null"
        ]
      },
      "link": {
        "$ref": "#/$defs/RepairLinkId",
        "description": "The link to repair."
      },
      "ref": {
        "description": "The new source, as one entry of `sketch.project`'s `refs` takes it (`{edge: [x,y,z],\nbody?, path?}`, `{face: …}`, `{vertex: …}`, `{body}`, `{sketch, curve}`, …); `path` names\nthe exact occurrence placement by occurrence ids."
      }
    },
    "required": [
      "link",
      "ref"
    ],
    "title": "RepairLinkParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.repair_link` returns.",
    "properties": {
      "curves": {
        "description": "Its curves' ids now.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dropped_constraints": {
        "description": "The constraints removed with geometry the new source doesn't have.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "link": {
        "description": "The link's id.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "points": {
        "description": "Its points' ids now.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "rebuilt": {
        "description": "The new geometry has another shape, so the link's curves were made again.",
        "type": "boolean"
      }
    },
    "required": [
      "link",
      "rebuilt",
      "dropped_constraints",
      "curves",
      "points"
    ],
    "title": "RepairLinkResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
