{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "view.navigator — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/registry-view.navigator.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/view.navigator.md)

[Current command](../commands/view.navigator.md)

## Registry fields

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.42.0**

```json
"style?: axes|cube|custom; body?: body name|null; texture?: themed|modeled; arrows?, home?: bool → the navigator as set; the app's view navigator, never saved in the design; never opens a dialog (a toolbar start opens the Custom View Navigator panel)"
```

**0.43.0**

```json
"style?: axes|custom; body?: body name|null; texture?: themed|modeled; arrows?, home?: bool → the navigator as set; the app's view navigator, never saved in the design; never opens a dialog (a toolbar start opens the Custom View Navigator panel)"
```

Native metadata comparison only; runtime compatibility is not verified.
