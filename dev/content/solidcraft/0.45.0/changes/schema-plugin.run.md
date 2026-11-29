{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "plugin.run — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-plugin.run.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/plugin.run.md)

[Current command](../commands/plugin.run.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/named ` | **Not present** | `` {"default": false, "description": "Called by name (`<plugin>.<entry>`, as a tool): a missing grant or a read entry's refusal\ncomes back naming the plugin, the grant and how to approve it, or the refused import.", "type": "boolean"} `` |

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/view ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PluginView"}, {"type": "null"}], "description": "The last view command the plugin called. The window moves the camera from this after\nthe run is accepted. Omitted when the plugin called none."} ` |

#### Value pair 1: ` /$defs `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "PluginView": {
    "description": "A view command a plugin called, for the window to apply after the run lands.\nThe last one in call order is the only one kept.",
    "oneOf": [
      {
        "description": "`view.fit`: frame the model, keeping the view direction.",
        "properties": {
          "kind": {
            "const": "fit",
            "type": "string"
          }
        },
        "required": [
          "kind"
        ],
        "type": "object"
      },
      {
        "description": "`view.home`: frame the model from the home direction.",
        "properties": {
          "kind": {
            "const": "home",
            "type": "string"
          }
        },
        "required": [
          "kind"
        ],
        "type": "object"
      },
      {
        "description": "A command stored this camera on its session (`view.apply` and the others that do).\n`null` when the command cleared it.",
        "properties": {
          "camera": true,
          "kind": {
            "const": "camera",
            "type": "string"
          }
        },
        "required": [
          "kind",
          "camera"
        ],
        "type": "object"
      },
      {
        "description": "`view.navigate`: the window applies this reply the way the navigator does.\nThe command does not store a camera on the session.",
        "properties": {
          "kind": {
            "const": "navigate",
            "type": "string"
          },
          "reply": true
        },
        "required": [
          "kind",
          "reply"
        ],
        "type": "object"
      }
    ]
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
