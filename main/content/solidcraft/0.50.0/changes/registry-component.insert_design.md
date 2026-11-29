{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "component.insert_design — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-component.insert_design.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/component.insert_design.md)

[Current command](../commands/component.insert_design.md)

## Registry fields

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.49.0**

```json
"path: a .sc design → a new component linked to it, holding its solid bodies as placed in that design, its canvases and decals where the design shows them, and a copy of its design properties; document?: the design itself, as its JSON, for a design open in the session that has no file yet: its bodies come in as they are and the link names no file (not with path); configuration?: a row name or id (null or omitted: the saved source state); name? (default: the design's name); parent?: component id or name (default: the active one); translate?: [x,y,z] in mm from the destination parent's origin (default [0,0,0], also with reuse); axis?: [x,y,z], angle?: radians or \"30 deg\", origin?: [x,y,z]; matrix?: [12 or 16 numbers] (row-major 3x4 or 4x4, its translation column numbers or length expressions) or to_matrix?: [12 or 16 numbers]; tolerance?: largest accepted |RᵀR − I| (default 1e-9, at most 1e-3); reuse?: bool (default false): insert a free occurrence, reusing an existing link to the same file and configuration when available"
```

**0.50.0**

```json
"path: a .sc design, or a file an installed importer plugin reads (format?: its plugin.entry, default the importer that claims the extension; options?: its declared options) → a new component linked to it, holding its solid bodies as placed in that design, its canvases and decals where the design shows them, and a copy of its design properties; document?: the design itself, as its JSON, for a design open in the session that has no file yet: its bodies come in as they are and the link names no file (not with path); configuration?: a row name or id (null or omitted: the saved source state); name? (default: the design's name); parent?: component id or name (default: the active one); translate?: [x,y,z] in mm from the destination parent's origin (default [0,0,0], also with reuse); axis?: [x,y,z], angle?: radians or \"30 deg\", origin?: [x,y,z]; matrix?: [12 or 16 numbers] (row-major 3x4 or 4x4, its translation column numbers or length expressions) or to_matrix?: [12 or 16 numbers]; tolerance?: largest accepted |RᵀR − I| (default 1e-9, at most 1e-3); reuse?: bool (default false): insert a free occurrence, reusing an existing link to the same file and configuration when available"
```

Native metadata comparison only; runtime compatibility is not verified.
