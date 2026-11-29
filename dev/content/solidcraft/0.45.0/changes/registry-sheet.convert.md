{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sheet.convert — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-sheet.convert.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sheet.convert.md)

[Current command](../commands/sheet.convert.md)

## Registry fields

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.43.0**

```json
"body; face: [x,y,z] on its large flat face (a plate of even thickness; recesses in one face up to half the thickness deep, such as an engraved label, become pockets of the sheet), or that face's name from model.faces; rule?; bends?: [[x,y,z] on sharp edges] (a solid or a shelled body: `face` is the fixed face and the flat faces reached from it across these edges become the sheet; a shell keeps its thickness, a solid takes the rule's inward; edges between two of those faces that are no bends are cut open with the rule's gap; a point in the middle of a chamfer between two faces, or on a bend modelled with its radius (a cylinder between two flat faces tangent to it, either skin), makes it one bend of the rule's radius at their virtual sharp; the faces' holes become cut-outs and their engravings, up to half the thickness deep, pockets)"
```

**0.45.0**

```json
"body (a solid or a surface body); rule?; bends?: [[x,y,z] on sharp edges]. (#6748) surfaces become the rule's sheet, its thickness, radius and reliefs whatever the body's: every face of the body but skip?: [faces left out, as points or names], each a panel however thin the body (a thin plate is six panels; sheet.recognize reads a body that is sheet metal already as one sheet); or, with face?: [x,y,z] on a face or its name from model.faces, and faces?: [more faces], those faces and every face a bend joins to them. No face is fixed. A cylinder or cone is a roll at its own radius, and a bend modelled with its radius is a bend (pick it on its roll); every sharp edge between two faces of the sheet is cut open with the rule's gap but the `bends`; a ring of bends is refused; the faces' holes become cut-outs, but engrave?: [the walls and floor of a recess in a face] makes that recess a pocket of the face's panel, as deep as its floor lies; panels whose material would overlap are refused, naming them; direction?: inside (default) | outside (the side of the faces the material lies on). The body becomes the folded sheet, and sheet.flat_pattern shows its flat"
```

Native metadata comparison only; runtime compatibility is not verified.
