{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "component.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-component.list.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/component.list.md)

[Current command](../commands/component.list.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/CompactPlacement/properties/bom_type ` | **Not present** | ` {"description": "How this occurrence counts in the bill of materials, in place of its component's type;\nleft out when it counts as its component.", "type": ["string", "null"]} ` |
| ` /$defs/PlacementInfo/properties/bom_type ` | **Not present** | ` {"description": "How this occurrence counts in the bill of materials, in place of its component's type;\nleft out when it counts as its component.", "type": ["string", "null"]} ` |
| ` /properties/active_path ` | See value pair 3 | See value pair 3 |
| ` /required ` | ` ["active", "components", "pending_moves"] ` | ` ["active", "active_path", "components", "pending_moves"] ` |

#### Value pair 3: ` /properties/active_path `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "The exact occurrence path selected for authoring, from the root to the active component.\nEmpty for component-only activation, including the design root; no placement is inferred.\nTo restore a nonempty path, call `component.activate` with `component: active`,\n`occurrence` set to the path's last id, and `path: active_path`.\nFor an empty path, pass only `component: active`; omit `occurrence` and `path`.",
  "items": {
    "format": "uint64",
    "minimum": 0,
    "type": "integer"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
