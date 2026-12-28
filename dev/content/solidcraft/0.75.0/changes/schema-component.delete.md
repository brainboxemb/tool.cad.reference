{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "component.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-component.delete.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.delete.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/ComponentList ` | **Not present** | ` {"description": "Components, each by id or name.", "items": {"$ref": "#/$defs/ComponentRef"}, "maxItems": 10000, "minItems": 1, "type": "array"} ` |
| ` /anyOf ` | **Not present** | ` [{"required": ["component"]}, {"required": ["components"]}] ` |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /not ` | **Not present** | ` {"required": ["component", "components"]} ` |
| ` /properties/component/description ` | ` "The component, by id or name." ` | `` "One component, by id or name. Not with `components`." `` |
| ` /properties/components ` | **Not present** | `` {"$ref": "#/$defs/ComponentList", "description": "Several components, by id or name, deleted together: the design is computed once after the\nlast, where a call for each computes it every time. Not with `component`."} `` |
| ` /required ` | ` ["component"] ` | **Not present** |

#### Value pair 3: ` /description `

**0.74.0**

```json
"Delete a component with its subcomponents, placements and features. Refused for the design\nitself, and for a tree that supplies a body transfer recorded outside it. Features outside it\nthat fail without it stay and are named in `failing`."
```

**0.75.0**

```json
"Delete a component, or several together, with their subcomponents, placements and features, as\none undo step. Refused for the design itself, and for a tree that supplies a body transfer\nrecorded outside it. Features outside them that fail without them stay and are named in\n`failing`."
```

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/deleted/description ` | ` "The components removed, by id: it and everything inside it." ` | ` "The components removed, by id: those asked for and everything inside them." ` |

Native metadata comparison only; runtime compatibility is not verified.
