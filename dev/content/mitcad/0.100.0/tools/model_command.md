{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "model_command",
  "type": "reference",
  "url": "/mitcad/0.100.0/tools/model_command.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.100.0/tools/model_command.json)

Apply a JSON model command, or an array of them, to a document. Look up its fields and JSON Schema (add\_feature: its feature type) with model\_reference first. Array: runs in order as one undo step. A refused entry stops it and undoes the entries before it (entry names it); an entry whose added or edited feature fails stops it, applied (stopped\_at; earlier entries stay). Reuse an earlier result without predicting ids: "as": "\<name\>" names it, \{"ref": "\<name\>.\<path\>"\} reads it (see the Array section of model\_reference). Query only for topology no result gives. Sketch IDs and points: In a sketch, points, curves and texts share one numbering (p3, c4, t5) and constraints and dimensions another (k6): take ids from results or the sketch query, never predict them. In an array, name an entry ("as": "l1") and a later entry takes its result with \{"ref": "l1.end"\} (the point at its end as written; l1.made.0: its curve). A point input \[x, y\] is always a new point, also where a curve ends; a text coordinate ("w/2") stays a dimension. To join a new curve to an end, give its id or ref, or hold the two ends together afterwards with a coincident constraint. Result: the document's state and what changed (changes); timeline: full gives the whole timeline and bodies instead, none neither; hints: up to 3 modeling tips (false omits them). Errors: isError is true only when a command is refused or a feature it added or edited fails; failed\_features lists every failed feature (edited, new). A failed feature stays in the timeline: edit it, or undo or delete\_feature. Unexpected result: model\_reference \{"guide": "bug-reporting"\}. Headless: import\_print\_profile and import\_slicer\_presets read only workspace sources into the design (into omitted or design; no project); inherited JSON needs a confined slicer folder. A mesh or CAD file comes in with model\_import; other file imports and external links are refused.

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` object \| array ` | Yes | One JSON command object \{"cmd": "\<name\>", ...its fields\}, for example \{"cmd": "add\_feature", "def": \{...\}\}, or an array of them run in order. JSON numbers are millimeters and radians; write "90 deg" for degrees. They are millimeters in a design in any length unit (the document query's units.length): convert a length the user gives in the design's unit, or write it as text, which is read in that unit ("0.875", "0.875 in"). model\_reference gives each command's fields. | minItems: ` 1 `; maxItems: ` 1000 ` |
| ` document ` | ` string ` | Yes | Explicit document handle returned by document\_create or document\_open | minLength: ` 1 `; maxLength: ` 256 ` |
| ` hints ` | ` boolean ` | No | Short modeling guidance for features added or edited by this call; false omits it | default: ` true ` |
| ` timeline ` | ` string ` | No | changed: what the command changed (default); full: the whole timeline and bodies; none: only the document's state | default: ` "changed" `; enum: ` ["changed", "full", "none"] ` |


### Structure: ` command `

- ` Array item ` — ` object `

### Exact MCP inputSchema

```json
{
  "additionalProperties": false,
  "properties": {
    "command": {
      "description": "One JSON command object {\"cmd\": \"<name>\", ...its fields}, for example {\"cmd\": \"add_feature\", \"def\": {...}}, or an array of them run in order. JSON numbers are millimeters and radians; write \"90 deg\" for degrees. They are millimeters in a design in any length unit (the document query's units.length): convert a length the user gives in the design's unit, or write it as text, which is read in that unit (\"0.875\", \"0.875 in\"). model_reference gives each command's fields.",
      "items": {
        "type": "object"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": [
        "object",
        "array"
      ]
    },
    "document": {
      "description": "Explicit document handle returned by document_create or document_open",
      "maxLength": 256,
      "minLength": 1,
      "type": "string"
    },
    "hints": {
      "default": true,
      "description": "Short modeling guidance for features added or edited by this call; false omits it",
      "type": "boolean"
    },
    "timeline": {
      "default": "changed",
      "description": "changed: what the command changed (default); full: the whole timeline and bodies; none: only the document's state",
      "enum": [
        "changed",
        "full",
        "none"
      ],
      "type": "string"
    }
  },
  "required": [
    "document",
    "command"
  ],
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.
