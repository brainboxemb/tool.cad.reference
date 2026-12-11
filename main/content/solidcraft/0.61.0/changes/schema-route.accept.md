{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "route.accept — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-route.accept.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/route.accept.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Accept a route's installation: solve the cable's shape where the parts are placed now and\nsave it on the route, with the anchor placements it was accepted at. Route Check's pose\nchain and the Cable body's rebuild are seeded from it, so a cable with two mirror shapes\nfollows the side the user installed instead of whichever side a cold solve lands on. One\nundo step. Editing the route's anchors or lengths clears it.",
    "properties": {
      "route": {
        "description": "A saved route, by id (a number) or name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "required": [
      "route"
    ],
    "title": "RouteAcceptParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `route.accept` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "length_mm": {
        "description": "The accepted installation's whole length, in mm.",
        "format": "double",
        "type": "number"
      },
      "name": {
        "description": "The route's name.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "route": {
        "description": "The route's id, unchanged by the acceptance.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "spans": {
        "description": "How many spans the accepted installation's centreline lists.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "route",
      "name",
      "spans",
      "length_mm"
    ],
    "title": "RouteAccepted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
