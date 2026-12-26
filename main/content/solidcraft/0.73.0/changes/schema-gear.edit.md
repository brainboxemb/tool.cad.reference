{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "gear.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-gear.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/gear.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/clearance/maximum ` | **Not present** | ` 0.6 ` |
| ` /properties/clearance/minimum ` | **Not present** | ` 0.0 ` |
| ` /properties/flank_points/maximum ` | **Not present** | ` 64 ` |
| ` /properties/flank_points/minimum ` | ` 0 ` | ` 2 ` |
| ` /properties/helix_angle/description ` | ` "New helix angle in degrees; 0 makes the teeth straight." ` | ` "New helix angle in degrees, from -45 to 45; 0 makes the teeth straight." ` |
| ` /properties/helix_angle/maximum ` | **Not present** | ` 45.0 ` |
| ` /properties/helix_angle/minimum ` | **Not present** | ` -45.0 ` |
| ` /properties/teeth/maximum ` | **Not present** | ` 1000 ` |
| ` /properties/teeth/minimum ` | ` 0 ` | ` 6 ` |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Change an inserted gear's values and rebuild its teeth in place; the component, its placement\nand its joints stay. One undo step."
```

**0.73.0**

```json
"Change an inserted gear's values and rebuild its teeth in place; the component, its placement\nand its joints stay. A straight external gear without a built-in bore can keep holes\ndrilled at positions after insertion. If an edit cannot keep them it leaves the design\nunchanged. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
