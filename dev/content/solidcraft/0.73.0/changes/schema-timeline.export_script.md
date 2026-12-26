{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.export_script — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.export_script.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.export_script.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Write the design's history as a command script that rebuilds it (`solidcraft-cli eval` and\n`run` replay it): one step per setting and feature, and a list of what the script leaves out.\nA design with components or joints is refused for now. The design is not changed."
```

**0.73.0**

```json
"Write the design's history as a command script that rebuilds it (`solidcraft-cli eval` and\n`run` replay it): one step per setting and feature, and a list of what the script leaves out.\nComponents, their placements and joints are exported. A design the script cannot rebuild is\nrefused with a \"not supported yet\" error that names the case: nested components or a nested\noccurrence path, bodies moved between components, a model parameter outside a sketch\ndimension, a timeline reordered relative to creation order in a design with components or\nplacements, an occurrence the replay would name differently, a component whose first\nplacement is missing or another's, a joint made as an assembly constraint, a joint whose snap\nthe export cannot express, a motion link on a joint the design does not keep, a gear,\nrack-and-pinion, screw or cam coupling, a standard part whose builder output was changed or\ncannot be rebuilt from its library entry, or whose rebuilt features would not keep their ids,\na linked design whose import feature is suppressed, missing or changed or would not keep its\nid, or a reference to an item the design does not have. The design is not changed."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ScriptAbout/properties/format/description ` | `` "The design file format the `timeline.add` steps hold features in." `` | `` "The design file format the `timeline.add` steps hold features in. Replaying the script runs\nthe format steps from it to the replaying build's on each of them (#34235)." `` |
| ` /$defs/ScriptAbout/properties/format_pending ` | **Not present** | `` {"description": "The pending format changes that format has, as a design file's `format_pending` lists them;\nleft out when there are none.", "items": {"type": "string"}, "type": "array"} `` |

Native metadata comparison only; runtime compatibility is not verified.
