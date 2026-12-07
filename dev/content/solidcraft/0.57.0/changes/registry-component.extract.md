{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "component.extract — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-component.extract.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/component.extract.md)

[Current command](../commands/component.extract.md)

## Registry fields

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` state ` | **Not present** | ` {"checked": null, "pressed": false} ` |

#### Value pair 1: ` params `

**0.56.0**

```json
"component: id or name of a component that is not linked; path: the .sc design to write → its history, subcomponents and their joints move to that design, and the component becomes linked to it (as component.insert_design makes it); returns path, file, feature, bodies, notices (what stays behind), warnings and copies (components that build the same bodies: see component.replace_with_link)"
```

**0.57.0**

```json
"component: id or name of a component that is not linked; path: the .sc design to write → its history, subcomponents and their joints move to that design, and the component becomes linked to it. A shared part linked to a file keeps its other placements here and links to the same file in the new design. It must contain only the link's imported solids, with no local modeling history, mesh bodies or subcomponents. Returns path, file, feature, bodies, notices, warnings and copies (see component.replace_with_link)"
```

Native metadata comparison only; runtime compatibility is not verified.
