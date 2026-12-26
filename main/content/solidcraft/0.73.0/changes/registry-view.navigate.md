{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.navigate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-view.navigate.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.navigate.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Views", "in_menu": true, "label": "Navigate View", "tab": "View"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"camera: Camera; direction?: [x,y,z] in the camera's up-axis frame; or action: left|right|up|down|clockwise|counterclockwise|turn_around|home|fit, degrees?: 0..180 (how far left|right|up|down|clockwise|counterclockwise turn; default 90), fit?: bool (frame the whole model from the new direction as well, as home does; default false); or motion: pan|orbit|zoom, delta?: [dx,dy] (pixels, each ±10000), free_orbit?: bool (orbit through poles, default false), viewport?: [width,height] (1..1000000, required for pan or pivot), pivot?: [x,y,z] (also keeps a pivot fixed across direction or turn actions), factor?: 0.05..20 (required for zoom), anchor?: [x,y,z] → camera, fit, continuous?"
```

**0.73.0**

```json
"camera: Camera; direction?: [x,y,z] in the camera's up-axis frame; or action: left|right|up|down|clockwise|counterclockwise|turn_around|level|home|fit, degrees?: 0..180 (how far left|right|up|down|clockwise|counterclockwise turn; default 90), fit?: bool (frame the whole model from the new direction as well, as home does; default false); or motion: pan|orbit|zoom, delta?: [dx,dy] (pixels, each ±10000), free_orbit?: bool (orbit through poles, default false), viewport?: [width,height] (1..1000000, required for pan or pivot), pivot?: [x,y,z] (also keeps a pivot fixed across direction or turn actions), factor?: 0.05..20 (required for zoom), anchor?: [x,y,z] → camera, fit, continuous?"
```

Native metadata comparison only; runtime compatibility is not verified.
