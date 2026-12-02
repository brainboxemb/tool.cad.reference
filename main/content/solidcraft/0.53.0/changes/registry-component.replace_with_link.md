{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "component.replace_with_link — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-component.replace_with_link.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/component.replace_with_link.md)

[Current command](../commands/component.replace_with_link.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.52.0**

```json
"component or components: [ids or names] of components that are not linked; with: a linked component, or path: a .sc design (its link here, else a new linked component) → each component's history goes and its placements become placements of the linked component; refused when its bodies are not the same as the link's; returns component, name, replaced and warnings"
```

**0.53.0**

```json
"component or components: [ids or names] of components that are not linked; with: a linked component, or path: a .sc design (its link here, one that holds the design in one component first, else a new linked component) → each component's history goes and its placements become placements of the linked component; refused when its bodies are not the same as the link's; returns component, name, replaced and warnings"
```

Native metadata comparison only; runtime compatibility is not verified.
