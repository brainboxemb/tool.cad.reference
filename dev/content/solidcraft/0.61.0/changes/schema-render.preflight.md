{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "render.preflight — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-render.preflight.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/render.preflight.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/experimental_executor ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /anyOf `

**0.57.0**

```json
[
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "adaptive"
          ],
          "type": "object"
        },
        {
          "required": [
            "backdrop"
          ],
          "type": "object"
        },
        {
          "required": [
            "caustics"
          ],
          "type": "object"
        },
        {
          "required": [
            "denoise_diagnostics"
          ],
          "type": "object"
        },
        {
          "required": [
            "denoise_settings"
          ],
          "type": "object"
        },
        {
          "required": [
            "finishing"
          ],
          "type": "object"
        },
        {
          "required": [
            "lens"
          ],
          "type": "object"
        },
        {
          "required": [
            "lighting"
          ],
          "type": "object"
        },
        {
          "required": [
            "linear_exr"
          ],
          "type": "object"
        },
        {
          "required": [
            "metal_energy_compensation"
          ],
          "type": "object"
        },
        {
          "required": [
            "nested_media"
          ],
          "type": "object"
        },
        {
          "required": [
            "supersampling"
          ],
          "type": "object"
        },
        {
          "required": [
            "texture_filtering"
          ],
          "type": "object"
        },
        {
          "required": [
            "tone_map"
          ],
          "type": "object"
        },
        {
          "required": [
            "transmission_samples"
          ],
          "type": "object"
        },
        {
          "required": [
            "volume"
          ],
          "type": "object"
        }
      ]
    },
    "properties": {
      "clamp_indirect": {
        "type": "null"
      },
      "denoise": {
        "enum": [
          false
        ]
      },
      "environment": {
        "additionalProperties": false,
        "properties": {
          "expected_sha256": {
            "pattern": "^[0-9a-f]{64}$",
            "type": [
              "string",
              "null"
            ]
          },
          "intensity": {
            "type": "number"
          },
          "path": {
            "type": "string"
          },
          "resource": {
            "pattern": "^[0-9a-f]{64}$",
            "type": [
              "string",
              "null"
            ]
          },
          "rotation_radians": {
            "type": "number"
          },
          "samples": {
            "maximum": 4294967295,
            "minimum": 0,
            "type": "integer"
          }
        },
        "type": [
          "object",
          "null"
        ]
      },
      "max_depth": {
        "type": "null"
      },
      "progressive": {
        "enum": [
          false
        ]
      },
      "raytrace": {
        "not": {
          "anyOf": [
            {
              "required": [
                "clear_coats"
              ],
              "type": "object"
            },
            {
              "required": [
                "textures"
              ],
              "type": "object"
            }
          ]
        }
      },
      "samples": {
        "type": "null"
      },
      "seed": {
        "type": "null"
      }
    }
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "led_samples"
          ],
          "type": "object"
        },
        {
          "required": [
            "led_strip"
          ],
          "type": "object"
        }
      ]
    },
    "properties": {
      "environment": {
        "anyOf": [
          {
            "type": "null"
          },
          {
            "additionalProperties": false,
            "properties": {
              "id": {
                "type": "string"
              },
              "intensity": {
                "type": "number"
              },
              "kind": {
                "enum": [
                  "builtin_hdr"
                ],
                "type": "string"
              },
              "rotation_rad": {
                "type": "number"
              }
            },
            "required": [
              "kind",
              "id"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "assume_linear_srgb": {
                "type": "boolean"
              },
              "expected_sha256": {
                "pattern": "^[0-9a-f]{64}$",
                "type": [
                  "string",
                  "null"
                ]
              },
              "intensity": {
                "type": "number"
              },
              "kind": {
                "enum": [
                  "hdr"
                ],
                "type": "string"
              },
              "path": {
                "type": "string"
              },
              "rotation_rad": {
                "type": "number"
              }
            },
            "required": [
              "kind",
              "path"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "assume_linear_srgb": {
                "type": "boolean"
              },
              "intensity": {
                "type": "number"
              },
              "kind": {
                "enum": [
                  "embedded_hdr"
                ],
                "type": "string"
              },
              "resource": {
                "pattern": "^[0-9a-f]{64}$",
                "type": "string"
              },
              "rotation_rad": {
                "type": "number"
              }
            },
            "required": [
              "kind",
              "resource"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "gradient": {
                "additionalProperties": false,
                "properties": {
                  "ground": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  },
                  "horizon": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  },
                  "zenith": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  }
                },
                "type": "object"
              },
              "intensity": {
                "type": "number"
              },
              "kind": {
                "enum": [
                  "sky"
                ],
                "type": "string"
              },
              "rotation_rad": {
                "type": "number"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
          }
        ]
      },
      "integrator": {
        "enum": [
          "raster"
        ]
      },
      "progressive": {
        "enum": [
          true
        ]
      },
      "raytrace": {
        "additionalProperties": false,
        "properties": {
          "clear_coats": {
            "type": "array"
          },
          "dielectrics": {
            "type": "array"
          },
          "textures": {
            "type": "array"
          }
        },
        "type": "object"
      }
    },
    "required": [
      "progressive"
    ]
  }
]
```

**0.61.0**

```json
[
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "adaptive"
          ],
          "type": "object"
        },
        {
          "required": [
            "backdrop"
          ],
          "type": "object"
        },
        {
          "required": [
            "caustics"
          ],
          "type": "object"
        },
        {
          "required": [
            "denoise_diagnostics"
          ],
          "type": "object"
        },
        {
          "required": [
            "denoise_settings"
          ],
          "type": "object"
        },
        {
          "required": [
            "experimental_executor"
          ],
          "type": "object"
        },
        {
          "required": [
            "finishing"
          ],
          "type": "object"
        },
        {
          "required": [
            "lens"
          ],
          "type": "object"
        },
        {
          "required": [
            "lighting"
          ],
          "type": "object"
        },
        {
          "required": [
            "linear_exr"
          ],
          "type": "object"
        },
        {
          "required": [
            "metal_energy_compensation"
          ],
          "type": "object"
        },
        {
          "required": [
            "nested_media"
          ],
          "type": "object"
        },
        {
          "required": [
            "supersampling"
          ],
          "type": "object"
        },
        {
          "required": [
            "texture_filtering"
          ],
          "type": "object"
        },
        {
          "required": [
            "tone_map"
          ],
          "type": "object"
        },
        {
          "required": [
            "transmission_samples"
          ],
          "type": "object"
        },
        {
          "required": [
            "volume"
          ],
          "type": "object"
        }
      ]
    },
    "properties": {
      "clamp_indirect": {
        "type": "null"
      },
      "denoise": {
        "enum": [
          false
        ]
      },
      "environment": {
        "additionalProperties": false,
        "properties": {
          "expected_sha256": {
            "pattern": "^[0-9a-f]{64}$",
            "type": [
              "string",
              "null"
            ]
          },
          "intensity": {
            "type": "number"
          },
          "path": {
            "type": "string"
          },
          "resource": {
            "pattern": "^[0-9a-f]{64}$",
            "type": [
              "string",
              "null"
            ]
          },
          "rotation_radians": {
            "type": "number"
          },
          "samples": {
            "maximum": 4294967295,
            "minimum": 0,
            "type": "integer"
          }
        },
        "type": [
          "object",
          "null"
        ]
      },
      "max_depth": {
        "type": "null"
      },
      "progressive": {
        "enum": [
          false
        ]
      },
      "raytrace": {
        "not": {
          "anyOf": [
            {
              "required": [
                "clear_coats"
              ],
              "type": "object"
            },
            {
              "required": [
                "textures"
              ],
              "type": "object"
            }
          ]
        }
      },
      "samples": {
        "type": "null"
      },
      "seed": {
        "type": "null"
      }
    }
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "led_samples"
          ],
          "type": "object"
        },
        {
          "required": [
            "led_strip"
          ],
          "type": "object"
        }
      ]
    },
    "properties": {
      "environment": {
        "anyOf": [
          {
            "type": "null"
          },
          {
            "additionalProperties": false,
            "properties": {
              "id": {
                "type": "string"
              },
              "intensity": {
                "type": "number"
              },
              "kind": {
                "enum": [
                  "builtin_hdr"
                ],
                "type": "string"
              },
              "rotation_rad": {
                "type": "number"
              }
            },
            "required": [
              "kind",
              "id"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "assume_linear_srgb": {
                "type": "boolean"
              },
              "expected_sha256": {
                "pattern": "^[0-9a-f]{64}$",
                "type": [
                  "string",
                  "null"
                ]
              },
              "intensity": {
                "type": "number"
              },
              "kind": {
                "enum": [
                  "hdr"
                ],
                "type": "string"
              },
              "path": {
                "type": "string"
              },
              "rotation_rad": {
                "type": "number"
              }
            },
            "required": [
              "kind",
              "path"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "assume_linear_srgb": {
                "type": "boolean"
              },
              "intensity": {
                "type": "number"
              },
              "kind": {
                "enum": [
                  "embedded_hdr"
                ],
                "type": "string"
              },
              "resource": {
                "pattern": "^[0-9a-f]{64}$",
                "type": "string"
              },
              "rotation_rad": {
                "type": "number"
              }
            },
            "required": [
              "kind",
              "resource"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "gradient": {
                "additionalProperties": false,
                "properties": {
                  "ground": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  },
                  "horizon": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  },
                  "zenith": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 3,
                    "minItems": 3,
                    "type": "array"
                  }
                },
                "type": "object"
              },
              "intensity": {
                "type": "number"
              },
              "kind": {
                "enum": [
                  "sky"
                ],
                "type": "string"
              },
              "rotation_rad": {
                "type": "number"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
          }
        ]
      },
      "integrator": {
        "enum": [
          "raster"
        ]
      },
      "progressive": {
        "enum": [
          true
        ]
      },
      "raytrace": {
        "additionalProperties": false,
        "properties": {
          "clear_coats": {
            "type": "array"
          },
          "dielectrics": {
            "type": "array"
          },
          "textures": {
            "type": "array"
          }
        },
        "type": "object"
      }
    },
    "required": [
      "progressive"
    ]
  }
]
```

#### Value pair 2: ` /properties/experimental_executor `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "Explicitly select the experimental Wavefront V2 image executor for a progressive request or saved gpu_path job. Saved options are authoritative. Never saved; no fallback.",
  "enum": [
    "wavefront_v2",
    null
  ],
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
