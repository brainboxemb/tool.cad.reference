{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.configure — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-config.configure.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.configure.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` params `

**0.61.0**

```json
"params?: [parameter names]; features?: [feature names or ids]; joints?: [joint ids or names]; materials?: [body names]; appearances?: [body names]; folders?: [folder ids or names] (columns to add; with no rows yet, a \"Default\" row takes the current values)"
```

**0.73.0**

```json
"params?: [parameter names]; features?: [feature names or ids]; joints?: [joint ids or names]; occurrences?: [placement ids]; materials?: [body names]; appearances?: [body names]; folders?: [folder ids or names]; welds?: [weld ids] (columns to add; with no rows yet, a \"Default\" row takes the current values)"
```

#### Value pair 2: ` ribbon `

**0.61.0**

Not present.

**0.73.0**

```json
[
  {
    "group": "Configure",
    "in_menu": true,
    "label": "Configure",
    "tab": "Model"
  },
  {
    "group": "Configurations",
    "in_menu": false,
    "label": "Configure",
    "tab": "Manage"
  },
  {
    "group": "Configure",
    "in_menu": true,
    "label": "Configure",
    "tab": "Sketch"
  },
  {
    "group": "Configure",
    "in_menu": true,
    "label": "Configure",
    "tab": "Sheet Metal"
  },
  {
    "group": "Configure",
    "in_menu": true,
    "label": "Configure",
    "tab": "Weldments"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
