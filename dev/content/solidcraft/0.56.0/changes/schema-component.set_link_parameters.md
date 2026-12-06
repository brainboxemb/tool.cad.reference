{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "component.set_link_parameters — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-component.set_link_parameters.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/component.set_link_parameters.md)

## Native metadata

```json
{
  "input": {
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
    "description": "`component.set_link_parameters` parameters.",
    "properties": {
      "component": {
        "$ref": "#/$defs/ComponentRef",
        "description": "The linked component, by id or name."
      },
      "merge": {
        "description": "Change only the parameters given and keep the link's other values (default false: the\ngiven ones replace them all). `parameters: {\"length\": \"800 mm\"}` with `merge: true` is a\nchange of the part's length alone.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "parameters": {
        "additionalProperties": true,
        "description": "The new values: the design's parameter names to expressions (`{\"length\": \"800 mm\"}`).\nThey replace the link's earlier ones; null or an empty object clears them. Values outside\nthe limits the design declares are refused and nothing changes.",
        "type": [
          "object",
          "null"
        ]
      }
    },
    "required": [
      "component",
      "parameters"
    ],
    "title": "SetLinkParametersParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `component.set_link_parameters` returns.",
    "properties": {
      "component": {
        "description": "The component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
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
      "parameters": {
        "additionalProperties": {
          "type": "string"
        },
        "description": "The parameters the link keeps now.",
        "type": "object"
      },
      "updated": {
        "description": "What Update Links reported for the component."
      }
    },
    "required": [
      "component",
      "parameters",
      "updated"
    ],
    "title": "SetLinkParametersResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
