{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "inspect.machinability — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-inspect.machinability.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/inspect.machinability.md)

[Current command](../commands/inspect.machinability.md)

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/Issue/properties/faces ` | **Not present** | ` {"description": "Both faces, for a finding between two faces (such as a narrow gap).", "items": {"format": "uint", "minimum": 0, "type": "integer"}, "maxItems": 2, "minItems": 2, "type": ["array", "null"]} ` |
| ` /$defs/Issue/properties/measured_mm/description ` | ` "The measured size in mm: the radius, the depth for a high ratio, the wall's thickness,\n0 for a sharp corner, the largest cutter the radius allows for a missing tool." ` | ` "The measured size in mm: the radius, the depth for a high ratio, the wall's thickness,\nthe gap's width, 0 for a sharp corner, the largest cutter the radius allows for a missing\ntool." ` |
| ` /$defs/IssueKind/oneOf ` | See value pair 3 | See value pair 3 |
| ` /$defs/Summary/properties/narrow_gaps ` | **Not present** | `` {"description": "`narrow_gap` findings.", "format": "uint", "minimum": 0, "type": "integer"} `` |
| ` /$defs/Summary/required ` | ` ["total_issues", "errors", "warnings", "sharp_internal_corners", "small_radii", "high_ld", "undercuts", "thin_walls", "no_matching_tools", "machinable_in_setups"] ` | ` ["total_issues", "errors", "warnings", "sharp_internal_corners", "small_radii", "high_ld", "undercuts", "thin_walls", "narrow_gaps", "no_matching_tools", "machinable_in_setups"] ` |
| ` /properties/issues/description ` | ` "The findings, bodies in order, each body's sharp corners, then its rounds, undercuts\nand thin walls." ` | ` "The findings, bodies in order, each body's sharp corners, then its rounds, undercuts,\nthin walls and narrow gaps." ` |
| ` /properties/narrow_gaps_checked ` | **Not present** | ` {"description": "Whether the narrow-gap pass ran to the end (false: too many planar faces, none reported).", "type": "boolean"} ` |
| ` /required ` | ` ["machine", "setups_used", "bodies_checked", "shadows_checked", "thin_walls_checked", "issues", "internal_radii", "tool_rationalization", "summary"] ` | ` ["machine", "setups_used", "bodies_checked", "shadows_checked", "thin_walls_checked", "narrow_gaps_checked", "issues", "internal_radii", "tool_rationalization", "summary"] ` |

#### Value pair 3: ` /$defs/IssueKind/oneOf `

**0.54.1**

```json
[
  {
    "const": "sharp_internal_corner",
    "description": "An inside corner with no radius along a setup: no round cutter cuts it.",
    "type": "string"
  },
  {
    "const": "small_internal_radius",
    "description": "An inside radius under the limit.",
    "type": "string"
  },
  {
    "const": "high_ld_ratio",
    "description": "An inside radius deeper than the cutter's reach over diameter allows.",
    "type": "string"
  },
  {
    "const": "undercut",
    "description": "A face no setup reaches.",
    "type": "string"
  },
  {
    "const": "thin_wall",
    "description": "A wall thinner than the limit.",
    "type": "string"
  },
  {
    "const": "no_matching_tool",
    "description": "An inside radius smaller than half the smallest shop cutter.",
    "type": "string"
  }
]
```

**0.56.0**

```json
[
  {
    "const": "sharp_internal_corner",
    "description": "An inside corner with no radius along a setup: no round cutter cuts it.",
    "type": "string"
  },
  {
    "const": "small_internal_radius",
    "description": "An inside radius under the limit.",
    "type": "string"
  },
  {
    "const": "high_ld_ratio",
    "description": "An inside radius deeper than the cutter's reach over diameter allows.",
    "type": "string"
  },
  {
    "const": "undercut",
    "description": "A face no setup reaches.",
    "type": "string"
  },
  {
    "const": "thin_wall",
    "description": "A wall thinner than the limit.",
    "type": "string"
  },
  {
    "const": "narrow_gap",
    "description": "Two planar walls facing each other along a setup, closer than the cutter diameter.",
    "type": "string"
  },
  {
    "const": "no_matching_tool",
    "description": "An inside radius smaller than half the smallest shop cutter.",
    "type": "string"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
