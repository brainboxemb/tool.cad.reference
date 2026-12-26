{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "body.mass — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-body.mass.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/body.mass.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Count bodies in the mass, or leave them out of it (a body there only to be seen).",
    "properties": {
      "bodies": {
        "default": null,
        "description": "Several bodies, by name. Give this, `body` or `component`.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "body": {
        "default": null,
        "description": "The body, by name. Give this, `bodies` or `component`.",
        "type": [
          "string",
          "null"
        ]
      },
      "component": {
        "anyOf": [
          {
            "$ref": "#/$defs/IdOrName"
          },
          {
            "type": "null"
          }
        ],
        "description": "The component whose own bodies to set, by id or name. Give this, `body` or `bodies`."
      },
      "include": {
        "description": "`false` leaves the bodies out of the mass: they add no mass, centre of mass or inertia to\nphysical properties, the bill of materials' weight or a physics export, and are still\ndrawn and exported as geometry. `true` counts them again.",
        "type": "boolean"
      }
    },
    "required": [
      "include"
    ],
    "title": "BodyMassParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `body.mass` returns.",
    "properties": {
      "bodies": {
        "description": "The bodies set.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "include": {
        "description": "Whether they now add their mass.",
        "type": "boolean"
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
      "bodies",
      "include"
    ],
    "title": "BodyMassResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
