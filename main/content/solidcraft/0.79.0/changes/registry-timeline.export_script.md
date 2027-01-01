{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "timeline.export_script — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-timeline.export_script.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.export_script.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"path?: write the script to this file → script: {commands: [...]} that rebuilds the design (solidcraft-cli eval/run), steps, path (as given), absolute_path (with path: the file written as an absolute path, left out when it can't be worked out), bytes (with path: the size of the file written), omitted: what the script leaves out (appearances, folders, views, configurations a replay cannot rebuild, print-face assignments, cable routes). Components, their placements and joints are exported. Refused as not supported yet: nested components or a nested occurrence path; bodies moved between components; a Cable body; a model parameter outside a sketch dimension; a timeline reordered relative to creation order in a design with components or placements; an occurrence the replay would name differently; a component whose first placement is missing or another's; a joint made as an assembly constraint; a joint whose snap the export cannot express; a motion link on a joint the design does not keep; a gear, rack-and-pinion, screw or cam coupling; a standard part whose builder output was changed or cannot be rebuilt from its library entry, or whose rebuilt features would not keep their ids; a linked design whose import feature is suppressed, missing or changed, or would not keep its id; a reference to an item the design does not have. Also listed in omitted, having no step: identification colours, drawings, notes, design notes, model annotations, welds, weld standard and symbol appearance, bodies excluded from mass, masses given to bodies, component mass overrides, joint dynamics, BOM types of placed parts, saved BOM item numbers, intended contacts, links from mirrored parts to their sources, named selections, spur gear settings, collision shapes, material contact properties, edge display of bodies, construction plane sizes, the design's Front and Top, plugin data, render settings, bend notes, plugin screens, the materials imported files gave their bodies"
```

**0.79.0**

```json
"path?: write the script to this file → script: {commands: [...]} that rebuilds the design (solidcraft-cli eval/run), steps, path (as given), absolute_path (with path: the file written as an absolute path, left out when it can't be worked out), bytes (with path: the size of the file written), omitted: what the script leaves out (appearances, folders, views, configurations a replay cannot rebuild, print-face assignments, cable routes). Components, their placements and joints are exported. Refused as not supported yet: nested components or a nested occurrence path; bodies moved between components; a Cable body; a model parameter outside a sketch dimension; a timeline reordered relative to creation order in a design with components or placements; an occurrence the replay would name differently; a component whose first placement is missing or another's; a joint made as an assembly constraint; a joint whose snap the export cannot express; a motion link on a joint the design does not keep; a gear, rack-and-pinion, screw or cam coupling; a standard part whose builder output was changed or cannot be rebuilt from its library entry, or whose rebuilt features would not keep their ids; a linked design whose import feature is suppressed, missing or changed, or would not keep its id; a reference to an item the design does not have. Also listed in omitted, having no step: identification colours, drawings, notes, design notes, model annotations, welds, weld standard and symbol appearance, bodies excluded from mass, masses given to bodies, component mass overrides, joint dynamics, BOM types of placed parts, saved BOM item numbers, intended contacts, links from mirrored parts to their sources, named selections, spur gear settings, collision shapes, material contact properties, body visual styles, edge display of bodies, construction plane sizes, the design's Front and Top, plugin data, render settings, bend notes, plugin screens, the materials imported files gave their bodies"
```

Native metadata comparison only; runtime compatibility is not verified.
