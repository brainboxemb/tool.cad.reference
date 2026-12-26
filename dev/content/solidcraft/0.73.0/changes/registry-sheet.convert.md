{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sheet.convert — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sheet.convert.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.convert.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Modify", "in_menu": true, "label": "Convert to Sheet Metal", "tab": "Model"}, {"group": "Create", "in_menu": true, "label": "Convert to Sheet Metal", "tab": "Sheet Metal"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"body (a solid or a surface body); rule?; bends?: [[x,y,z] on sharp edges]. (#6748) surfaces become the rule's sheet, its thickness, radius and reliefs whatever the body's: every face of the body but skip?: [faces left out, as points or names], each a panel however thin the body (a thin plate is six panels; sheet.recognize reads a body that is sheet metal already as one sheet); or, with face?: [x,y,z] on a face or its name from model.faces, and faces?: [more faces], those faces and every face a bend joins to them. No face is fixed. A cylinder or cone is a roll at its own radius, and a bend modelled with its radius is a bend (pick it on its roll); every sharp edge between two faces of the sheet is cut open with the rule's gap but the `bends`; a ring of bends that doesn't close (a tube's walls) is refused, one that does (strips bent alike, side by side between two panels) is not; the faces' holes become cut-outs, but engrave?: [the walls and floor of a recess in a face] makes that recess a pocket of the face's panel, as deep as its floor lies; panels whose material would overlap are refused, naming them; direction?: inside (default) | outside (the side of the faces the material lies on). The folded sheet takes the body's place as a body of its own, named after the body, and sheet.flat_pattern shows its flat; keep_body?: bool (true: the body stays beside the sheet, which takes the next free name, `Block (2)`, so one body can be the template for several sheets; default false). Turning it off or on later never renames the sheet"
```

**0.73.0**

```json
"body (a solid or a surface body); rule?; bends?: [[x,y,z] on sharp edges]. (#6748) surfaces become the rule's sheet, its thickness, radius and reliefs whatever the body's: every face of the body but skip?: [faces left out, as points or names], each a panel however thin the body (a thin plate is six panels; sheet.recognize reads a body that is sheet metal already as one sheet); or, with face?: [x,y,z] on a face or its name from model.faces, and faces?: [more faces], those faces and every face a bend joins to them. No face is fixed. A cylinder or cone is a roll at its own radius, and a bend modelled with its radius is a bend (pick it on its roll); every sharp edge between two faces of the sheet is cut open with the rule's gap but the `bends`; a ring of bends that doesn't close (a tube's walls) is refused, one that does (strips bent alike, side by side between two panels) is not; the faces' holes become cut-outs, but engrave?: [the walls and floor of a recess in a face] makes that recess a pocket of the face's panel, as deep as its floor lies; panels whose material would overlap are refused, naming them; direction?: inside (default) | outside (the side of the faces the material lies on). The folded sheet takes the body's place as a body of its own, named after the body, and sheet.flat_pattern shows its flat; keep_body?: bool (true: the body stays beside the sheet, which takes the next free name, `Block (2)`, so one body can be the template for several sheets; default false). Turning it off or on later never renames the sheet; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
