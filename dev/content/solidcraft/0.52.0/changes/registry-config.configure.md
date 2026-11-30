{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "config.configure — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-config.configure.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/config.configure.md)

[Current command](../commands/config.configure.md)

## Registry fields

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.50.0**

```json
"params?: [parameter names]; features?: [feature names]; materials?: [body names]; appearances?: [body names] (columns to add; with no rows yet, a \"Default\" row takes the current values)"
```

**0.52.0**

```json
"params?: [parameter names]; features?: [feature names]; joints?: [joint ids or names]; materials?: [body names]; appearances?: [body names]; folders?: [folder ids or names] (columns to add; with no rows yet, a \"Default\" row takes the current values)"
```

Native metadata comparison only; runtime compatibility is not verified.
