{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-timeline.inspect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/FeatureInfo/properties/changed_bodies ` | **Not present** | `` {"description": "The bodies there before the feature whose geometry the feature changed. Left out as\n`created_bodies` is.", "items": {"type": "string"}, "type": ["array", "null"]} `` |
| ` /$defs/FeatureInfo/properties/created_bodies ` | **Not present** | ` {"description": "The bodies the feature made, from the model just before it and just after it. Left out\nwhen the feature is rolled back, suppressed or fails, so it built nothing.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /$defs/FeatureInfo/properties/design_units ` | See value pair 3 | See value pair 3 |
| ` /$defs/FeatureInfo/properties/notice ` | See value pair 4 | See value pair 4 |
| ` /$defs/FeatureInfo/properties/removed_bodies ` | **Not present** | `` {"description": "The bodies there before the feature and gone after it (a Combine's tools). Left out as\n`created_bodies` is.", "items": {"type": "string"}, "type": ["array", "null"]} `` |
| ` /$defs/FeatureInfo/required ` | ` ["id", "name", "type", "type_name", "suppressed", "rolled_back", "definition", "omitted", "inputs", "error", "warning"] ` | ` ["id", "name", "type", "type_name", "suppressed", "rolled_back", "design_units", "definition", "omitted", "inputs", "error", "warning"] ` |
| ` /$defs/FeatureInput/properties/unit/description ` | ` "The unit its number is read in." ` | `` "The unit its number is read in. Length arithmetic without a unit is read in `design_units`." `` |
| ` /$defs/FeatureNotice ` | See value pair 8 | See value pair 8 |
| ` /$defs/ListedFeature/properties/changed_bodies ` | **Not present** | `` {"description": "The bodies there before the feature whose geometry the feature changed. Left out as\n`created_bodies` is.", "items": {"type": "string"}, "type": ["array", "null"]} `` |
| ` /$defs/ListedFeature/properties/created_bodies ` | **Not present** | ` {"description": "The bodies the feature made, from the model just before it and just after it. Left out\nwhen the feature is rolled back, suppressed or fails, so it built nothing.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /$defs/ListedFeature/properties/design_units ` | See value pair 11 | See value pair 11 |
| ` /$defs/ListedFeature/properties/notice ` | See value pair 12 | See value pair 12 |
| ` /$defs/ListedFeature/properties/removed_bodies ` | **Not present** | `` {"description": "The bodies there before the feature and gone after it (a Combine's tools). Left out as\n`created_bodies` is.", "items": {"type": "string"}, "type": ["array", "null"]} `` |
| ` /$defs/ListedFeature/required ` | ` ["id", "name", "type", "type_name", "suppressed", "rolled_back", "definition", "omitted", "inputs", "error", "warning", "component"] ` | ` ["id", "name", "type", "type_name", "suppressed", "rolled_back", "design_units", "definition", "omitted", "inputs", "error", "warning", "component"] ` |
| ` /$defs/NoticeAction ` | See value pair 15 | See value pair 15 |

#### Value pair 3: ` /$defs/FeatureInfo/properties/design_units `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "The units of the design. A length in `definition` or `inputs` that is arithmetic without a unit,\nsuch as `1/4`, is read in them. `timeline.add` takes it, so the length stays the same in a design\nwith other units.",
  "type": "string"
}
```

#### Value pair 4: ` /$defs/FeatureInfo/properties/notice `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/FeatureNotice"
    },
    {
      "type": "null"
    }
  ],
  "description": "That a join kept pieces that only touch as separate bodies, with the edit that makes them\none body, as the reply of a new feature says it. Absent when it kept none."
}
```

#### Value pair 8: ` /$defs/FeatureNotice `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "Something a feature's result tells the user without stopping them, with an action to take.",
  "properties": {
    "action": {
      "$ref": "#/$defs/NoticeAction",
      "description": "The command that changes the feature as the notice offers."
    },
    "contact": {
      "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "message": {
      "description": "The text to show.",
      "type": "string"
    }
  },
  "required": [
    "message",
    "contact",
    "action"
  ],
  "type": "object"
}
```

#### Value pair 11: ` /$defs/ListedFeature/properties/design_units `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "The units of the design. A length in `definition` or `inputs` that is arithmetic without a unit,\nsuch as `1/4`, is read in them. `timeline.add` takes it, so the length stays the same in a design\nwith other units.",
  "type": "string"
}
```

#### Value pair 12: ` /$defs/ListedFeature/properties/notice `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/FeatureNotice"
    },
    {
      "type": "null"
    }
  ],
  "description": "That a join kept pieces that only touch as separate bodies, with the edit that makes them\none body, as the reply of a new feature says it. Absent when it kept none."
}
```

#### Value pair 15: ` /$defs/NoticeAction `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A command a notice offers to run.",
  "properties": {
    "command": {
      "description": "The command's id.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "label": {
      "description": "The action's label.",
      "type": "string"
    },
    "params": {
      "description": "Its parameters."
    }
  },
  "required": [
    "label",
    "command",
    "params"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
