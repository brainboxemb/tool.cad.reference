{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.insert_gerber — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-file.insert_gerber.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.insert_gerber.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Files", "in_menu": true, "label": "Insert PCB", "tab": "Insert"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"set?: a board's files as one: a zip, a folder, or any file in the board's folder; each file's layer is found from what it says (Gerber X2, Excellon), the job file (.gbrjob, which also gives thickness and finish) and its name, and outline, drills and layers then name files in the set to use instead; or a KiCad board (.kicad_pcb, or a .kicad_pro standing for its board), inserted as a component linked to the board file, with thickness?, components?, copper?, silkscreen?, holes?, color? and representation? as doc.open reads a board (ignored for a set of files); outline: path of the board outline Gerber (RS-274X) layer | outline_text: its text; drills?: path or [paths] of Excellon drill files (up to 16) and/or drills_text?: text or [texts]; thickness?: mm (default 1.6, more than 0, at most 20 for a set of files or 1000 for a KiCad board); name?: the new component's (default: the outline file's name without its extension, or Board); origin?: file (default: keep the files' coordinates) | corner (the lower-left corner of the box around the outline at the origin); layers?: {top_copper?, bottom_copper?, top_mask?, bottom_mask?, top_silk?, bottom_silk?: path of that Gerber layer} and/or layers_text?: the same keys with the layers' text; finish?: hasl (default) | enig, how bare copper looks → {component, component_name, sketch, feature, body, bodies, holes, slots, skipped, thickness, offset: [x, y] added to the files' coordinates, layer_sketches?: ids, prints?: names, warnings}, or, for a KiCad board, {component, component_name, occurrence, feature, name, bodies, created_bodies, board_path, board_solid?, subcomponents?, rigid_members?, warnings}: a new component in the active one, named after the board, holding a sketch Outline on XY with the outline (closed loops inside it are cut-outs) and every hole and slot wholly inside the board, and one extrude of the board by its thickness as the body Board; its properties pcb.outline, pcb.drills and pcb.thickness name the files and the thickness; a hole or slot outside the board or across its edge is skipped with a warning; gaps in the outline up to 0.05 mm are closed with a line and a warning, a wider gap is refused, naming it; each layer given is kept exactly as hidden sketches in the component (Top copper, Bottom mask...) and the board gets each side's printed look (solder mask, copper, finish, silkscreen) as an image on its face, Top print and Bottom print; component properties pcb.<layer> name the layer files. A sketch being edited is finished first. One undo step"
```

**0.73.0**

```json
"set?: a board's files as one: a zip, a folder, or any file in the board's folder; each file's layer is found from what it says (Gerber X2, Excellon), the job file (.gbrjob, which also gives thickness and finish) and its name, and outline, drills and layers then name files in the set to use instead; or a KiCad board (.kicad_pcb, or a .kicad_pro standing for its board), inserted as a component linked to the board file, with thickness?, components?, copper?, solder_mask?, silkscreen?, holes?, color?, representation? and component_bodies? as doc.open reads a board (ignored for a set of files); outline: path of the board outline Gerber (RS-274X) layer | outline_text: its text; drills?: path or [paths] of Excellon drill files (up to 16) and/or drills_text?: text or [texts]; thickness?: mm (default 1.6, more than 0, at most 20 for a set of files or 1000 for a KiCad board); name?: the new component's (default: the outline file's name without its extension, or Board); origin?: file (default: keep the files' coordinates) | corner (the lower-left corner of the box around the outline at the origin); layers?: {top_copper?, bottom_copper?, top_mask?, bottom_mask?, top_silk?, bottom_silk?: path of that Gerber layer} and/or layers_text?: the same keys with the layers' text; finish?: hasl (default) | enig, how bare copper looks → {component, component_name, sketch, feature, body, bodies, holes, slots, skipped, thickness, offset: [x, y] added to the files' coordinates, layer_sketches?: ids, prints?: names, warnings}, or, for a KiCad board, {component, component_name, occurrence, feature, name, bodies, created_bodies, board_path, board_solid?, subcomponents?, rigid_members?, warnings}: a new component in the active one, named after the board, holding a sketch Outline on XY with the outline (closed loops inside it are cut-outs) and every hole and slot wholly inside the board, and one extrude of the board by its thickness as the body Board; its properties pcb.outline, pcb.drills and pcb.thickness name the files and the thickness; a hole or slot outside the board or across its edge is skipped with a warning; gaps in the outline up to 0.05 mm are closed with a line and a warning, a wider gap is refused, naming it; each layer given is kept exactly as hidden sketches in the component (Top copper, Bottom mask...) and the board gets each side's printed look (solder mask, copper, finish, silkscreen) as an image on its face, Top print and Bottom print; component properties pcb.<layer> name the layer files. A sketch being edited is finished first. One undo step"
```

Native metadata comparison only; runtime compatibility is not verified.
