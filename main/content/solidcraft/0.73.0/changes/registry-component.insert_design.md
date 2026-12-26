{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.insert_design — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-component.insert_design.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.insert_design.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Components", "in_menu": false, "label": "Insert", "tab": "Assemble"}, {"group": "Files", "in_menu": true, "label": "Insert Design", "tab": "Insert"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"path: a .sc design, or a file an installed importer plugin reads (format?: its plugin.entry, default the importer that claims the extension; options?: its declared options) → a new component linked to it, holding its solid bodies as placed in that design, its canvases and decals where the design shows them, and a copy of its design properties; document?: the design itself, as its JSON, for a design open in the session that has no file yet: its bodies come in as they are and the link names no file (not with path); configuration?: a row name or id (null or omitted: the saved source state); configuration_identity?: expected row creation identity, an unsigned integer or null for a legacy row without one (requires an explicit non-null configuration; omitted: unchecked); parameters?: {name: expression} values to build the design with on top of the row (kept with the link; refused outside the limits the design declares); name? (default: the design's name); parent?: component id or name (default: the active one); translate?: [x,y,z] in mm from the destination parent's origin (default [0,0,0], also with reuse); axis?: [x,y,z], angle?: radians or \"30 deg\", origin?: [x,y,z]; matrix?: [12 or 16 numbers] (row-major 3x4 or 4x4, its translation column numbers or length expressions) or to_matrix?: [12 or 16 numbers]; tolerance?: largest accepted |RᵀR − I| (default 1e-9, at most 1e-3); reuse?: bool (default false): insert a free occurrence, reusing an existing link to the same file and configuration when available; structure?: bool (default false: every body goes into the one new component, whatever components the design has; true: a design with components of its own (an assembly) comes in as a subassembly: its components and their occurrences are kept as components inside the new one, each with its part properties, and stay where that design has them, so it moves as one (rigid; a joint made here to one of its components moves the whole of it) → subcomponents); flexible?: bool (default false: rigid; true: the components are kept as with `structure`, and this occurrence is flexible: the design's own joints are joints here too, on this occurrence's own copy of its components, named as there or `<occurrence>: <name>` where the name is taken, so joint.drive moves them; each occurrence is rigid or flexible on its own and has its own pose; also with reuse; a design without joints stays rigid) → joints; with reuse and a link to the file there already → occurrence, component, and warnings when `structure` is not how that link keeps the design (component.link_mode changes a link); a design with more components than a link keeps (5000, or 20000 occurrences) is refused with `structure: true`, and with `flexible` alone comes in as one component, with a warning"
```

**0.73.0**

```json
"path: a .sc design, or a file an installed importer plugin reads (format?: its plugin.entry, default the importer that claims the extension; options?: its declared options) → a new component linked to it, holding its solid bodies as placed in that design, its canvases and decals where the design shows them, and a copy of its design properties; document?: the design itself, as its JSON, for a design open in the session that has no file yet: its bodies come in as they are and the link names no file (not with path); configuration?: a row name or id (null or omitted: the saved source state); configuration_identity?: expected row creation identity, an unsigned integer or null for a legacy row without one (requires an explicit non-null configuration; omitted: unchecked); parameters?: {name: expression} values to build the design with on top of the row (kept with the link; refused outside the limits the design declares); name? (default: the design's name); parent?: component id or name (default: the active one); translate?: [x,y,z] in mm from the destination parent's origin (default [0,0,0], also with reuse); axis?: [x,y,z], angle?: radians (a plain number; the reply adds angle_note saying so) or \"30 deg\", origin?: [x,y,z]; matrix?: [12 or 16 numbers] (row-major 3x4 or 4x4, its translation column numbers or length expressions; component.list's transform is column-major: transpose it) or to_matrix?: [12 or 16 numbers]; tolerance?: largest accepted |RᵀR − I| (default 1e-9, at most 1e-3); reuse?: bool (default false): insert a free occurrence, reusing an existing link to the same file and configuration when available; structure?: bool (default false: every body goes into the one new component, whatever components the design has; true: a design with components of its own (an assembly) comes in as a subassembly: its components and their occurrences are kept as components inside the new one, each with its part properties, and stay where that design has them, so it moves as one (rigid; a joint made here to one of its components moves the whole of it) → subcomponents); flexible?: bool (default false: rigid; true: the components are kept as with `structure`, and this occurrence is flexible: the design's own joints are joints here too, on this occurrence's own copy of its components, named as there or `<occurrence>: <name>` where the name is taken, so joint.drive moves them; each occurrence is rigid or flexible on its own and has its own pose; also with reuse; a design without joints stays rigid) → joints; with reuse and a link to the file there already → occurrence, component, and warnings when `structure` is not how that link keeps the design (component.link_mode changes a link); a design with more components than a link keeps (5000, or 20000 occurrences) is refused with `structure: true`, and with `flexible` alone comes in as one component, with a warning"
```

Native metadata comparison only; runtime compatibility is not verified.
