{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.minimum_radius — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.minimum_radius.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.minimum_radius.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Surface Quality", "in_menu": true, "label": "Minimum Radius Analysis", "tab": "Inspect"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"curves?: [sketch curve ids] (sketch?) | edges?: [[x,y,z]…] | faces?: [[x,y,z]…] (default: every face of every body); the smallest radius of curvature of each and where it is"
```

**0.73.0**

```json
"curves?: [sketch curve ids] (sketch?) | edges?: [[x,y,z]…] | faces?: [[x,y,z]…] (default: every face of every shown body; hidden bodies are left out, and no pick finds them); the smallest radius of curvature of each and where it is; unmeasured: how many faces could not be read and are left out of min_radius"
```

Native metadata comparison only; runtime compatibility is not verified.
