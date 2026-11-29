{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "view.navigator — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-view.navigator.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/view.navigator.md)

[Current command](../commands/view.navigator.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs/NavigatorStyle/enum ` | ` ["axes", "cube", "custom"] ` | ` ["axes", "custom"] ` |
| ` /properties/arrows/description ` | ` "The cube's orbit and roll arrows around the custom navigator. Default: unchanged." ` | ` "The orbit and roll arrows around the custom navigator. Default: unchanged." ` |
| ` /properties/body/description ` | See value pair 3 | See value pair 3 |
| ` /properties/home/description ` | ` "The cube's Home button beside the custom navigator. Default: unchanged." ` | ` "The Home button beside the custom navigator. Default: unchanged." ` |
| ` /properties/style/description ` | ` "The navigator: signed axes, the cube, or a custom body (the cube until a body is\nchosen). Default: unchanged." ` | ` "The navigator: signed axes, or a custom body (the signed axes until a body is\nchosen). Default: unchanged." ` |
| ` /properties/texture/description ` | `` "The custom navigator's colours: the cube's (`themed`) or the body's own appearance and\nedge colour (`modeled`). Default: unchanged." `` | `` "The custom navigator's colours: the theme's (`themed`) or the body's own appearance and\nedge colour (`modeled`). Default: unchanged." `` |

#### Value pair 3: ` /properties/body/description `

**0.42.0**

```json
"A body of the open design for the custom navigator to draw; the app keeps a snapshot of\nit, so it stays when the design closes. `null`: no body (the cube again). A body over\n10,000 triangles, or whose thinnest width is under a fifth of its widest, is refused.\nDefault: unchanged."
```

**0.43.0**

```json
"A body of the open design for the custom navigator to draw; the app keeps a snapshot of\nit, so it stays when the design closes. `null`: no body (the signed axes again). A body over\n10,000 triangles, or whose thinnest width is under a fifth of its widest, is refused.\nDefault: unchanged."
```

## Output: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs/NavigatorStyle/enum ` | ` ["axes", "cube", "custom"] ` | ` ["axes", "custom"] ` |
| ` /properties/arrows/description ` | ` "The cube's orbit and roll arrows around the custom navigator. Default: unchanged." ` | ` "The orbit and roll arrows around the custom navigator. Default: unchanged." ` |
| ` /properties/body/description ` | See value pair 3 | See value pair 3 |
| ` /properties/home/description ` | ` "The cube's Home button beside the custom navigator. Default: unchanged." ` | ` "The Home button beside the custom navigator. Default: unchanged." ` |
| ` /properties/style/description ` | ` "The navigator: signed axes, the cube, or a custom body (the cube until a body is\nchosen). Default: unchanged." ` | ` "The navigator: signed axes, or a custom body (the signed axes until a body is\nchosen). Default: unchanged." ` |
| ` /properties/texture/description ` | `` "The custom navigator's colours: the cube's (`themed`) or the body's own appearance and\nedge colour (`modeled`). Default: unchanged." `` | `` "The custom navigator's colours: the theme's (`themed`) or the body's own appearance and\nedge colour (`modeled`). Default: unchanged." `` |

#### Value pair 3: ` /properties/body/description `

**0.42.0**

```json
"A body of the open design for the custom navigator to draw; the app keeps a snapshot of\nit, so it stays when the design closes. `null`: no body (the cube again). A body over\n10,000 triangles, or whose thinnest width is under a fifth of its widest, is refused.\nDefault: unchanged."
```

**0.43.0**

```json
"A body of the open design for the custom navigator to draw; the app keeps a snapshot of\nit, so it stays when the design closes. `null`: no body (the signed axes again). A body over\n10,000 triangles, or whose thinnest width is under a fifth of its widest, is refused.\nDefault: unchanged."
```

Native metadata comparison only; runtime compatibility is not verified.
