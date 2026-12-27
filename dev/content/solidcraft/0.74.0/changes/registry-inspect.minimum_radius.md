{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "inspect.minimum_radius — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-inspect.minimum_radius.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.minimum_radius.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.73.0**

```json
"curves?: [sketch curve ids] (sketch?) | edges?: [[x,y,z]…] | faces?: [[x,y,z]…] (default: every face of every shown body; hidden bodies are left out, and no pick finds them); the smallest radius of curvature of each and where it is; unmeasured: how many faces could not be read and are left out of min_radius"
```

**0.74.0**

```json
"curves?: [sketch curve ids, flat or 3D] (sketch?) | edges?: [[x,y,z]…] | faces?: [[x,y,z]…] (default: every face of every shown body; hidden bodies are left out, and no pick finds them); the smallest radius of curvature of each and where it is; unmeasured: how many faces could not be read and are left out of min_radius; joins: where two of the curves and edges meet end to end, as inspect.curvature_comb gives them"
```

Native metadata comparison only; runtime compatibility is not verified.
