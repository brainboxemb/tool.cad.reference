{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.break_link — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-component.break_link.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.break_link.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Links", "in_menu": false, "label": "Break Link", "tab": "Insert"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"component: id or name of a linked component — its design's history comes in and becomes the component's own, as one undo step: features, sketches, subcomponents and their joints and motion, looks, and the user parameters they use (renamed `w_2` when this design has a `w`); the component keeps its id, name, placements (all of them stay placements of this one component), joints and the looks given here; links inside that design are broken the same way, so nothing stays linked. A design that can't be read (missing, unreadable, not allowed) or whose history can't come in keeps its bodies as they are, without history, and warnings say which file and why; a STEP file or a file an importer read has no history and keeps its bodies. A link that keeps the design's components is the exception: its components are already components of this design, so they stay as ordinary components with the bodies the link read and its history is not brought in (its components would come a second time; a notice says so), after every flexible occurrence is made rigid. Returns path, history (whether it came in), features, components, parameters, renamed_parameters [{from, to}], nested_links, notices and warnings"
```

**0.73.0**

```json
"component: id or name of a linked component — its design's history comes in and becomes the component's own, as one undo step: features, sketches, subcomponents and their joints and motion, looks, and the user parameters they use (renamed `w_2` when this design has a `w`); the component keeps its id, name, placements (all of them stay placements of this one component), joints and the looks given here; links inside that design are broken the same way, so nothing stays linked. A design that can't be read (missing, unreadable, not allowed) or whose history can't come in keeps its bodies as they are, without history, and warnings say which file and why; a STEP file or a file an importer read has no history and keeps its bodies. A link that keeps the design's components is the exception: its components are already components of this design, so they stay as ordinary components with the bodies the link read and its history is not brought in (its components would come a second time; a notice says so), after every flexible occurrence is made rigid: warnings name the joints that removes, and say that the components, held by the link before, can now move on their own. Returns path, history (whether it came in), features, components, parameters, renamed_parameters [{from, to}], nested_links, notices and warnings"
```

Native metadata comparison only; runtime compatibility is not verified.
