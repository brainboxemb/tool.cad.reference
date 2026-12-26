{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.group.properties — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.group.properties.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.group.properties.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"group: id; scale?: fixed|free; name? (empty removes it); add?: [curve ids]; remove?: [member ids]; show_constraints?: bool (draw the constraints and dimensions the group holds while it is closed, faded; default as it is, and hidden on a new group). Captures the group's shape again from where its curves are now; held constraints no longer inside it are released as Ungroup releases them (`dropped` lists those removed). Refused while the group is open (sketch.group.open), except show_constraints given alone, which changes nothing else. Returns as sketch.group.make"
```

**0.73.0**

```json
"group: id; scale?: fixed|free; name? (empty removes it); add?: [curve ids]; remove?: [member ids]; show_constraints?: bool (draw the constraints and dimensions the group holds while it is closed, faded; default as it is, and hidden on a new group). Captures the group's shape again from where its curves are now; held constraints no longer inside it are released as Ungroup releases them (`dropped` lists those removed). Refused while the group is open (sketch.group.open), except show_constraints given alone, which changes nothing else. Returns as sketch.group.make; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

Native metadata comparison only; runtime compatibility is not verified.
