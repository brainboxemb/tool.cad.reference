{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "component.update_links — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-component.update_links.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/component.update_links.md)

[Current command](../commands/component.update_links.md)

## Registry fields

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.43.0**

```json
"component?: id or name (default: every linked component); components?: a list of ids or names, which goes on past a design it cannot read (that one keeps its bodies, is named in failed and gets a warning) — reads the linked designs again and replaces their bodies where they changed, as one undo step; → updated, unchanged, failed ([{component, name, error}]), warnings (also joints whose faces are gone or that no longer solve)"
```

**0.45.0**

```json
"component?: id or name (default: every linked component); components?: a list of ids or names, which goes on past a design it cannot read (that one keeps its bodies, is named in failed and gets a warning) — reads the linked designs again and replaces their bodies where they changed, and their part properties (part number, revision…) where the design changed them and this design did not, as one undo step; → updated, unchanged, failed ([{component, name, error}]), warnings (also joints whose faces are gone or that no longer solve)"
```

Native metadata comparison only; runtime compatibility is not verified.
