{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "render.start",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/render.start.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/render.start.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/render.start.json)

## Input JSON Schema

An image request. With \`progressive: true\` it is the GPU form, without it the runtime form; each refuses the other form's keys. Render Image captures the product and queues a job; Check Render Request checks the request and estimates its cost without queuing anything. Neither changes the design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` adaptive ` | ` object \| null ` | No | GPU: adaptive sampling: \`pilot\_samples\`, \`min\_samples\`, \`relative\_error\`, \`absolute\_error\` and \`coverage\_error\`. Default: none, the same samples for every pixel. |  |
| ` aging ` | ` array ` of (` object `) | No | Aging layers for the bodies, at most 8: with \`integrator: raytrace\` on the CPU, or on the GPU with \`progressive: true\`; the raster executor refuses them. Default: none. | maxItems: ` 8 ` |
| ` backdrop ` | ` object \| null ` | No | GPU: a gradient behind the product, as Regrade Linear Master's \`presentation\` takes it. Default: none. |  |
| ` caustics ` | ` object \| null ` | No | GPU: photon caustics: \`photons\`, \`radius\_mm\`, \`max\_depth\`, \`seed\` and the optional \`area\_lights\`, \`environment\`, \`guided\_emission\` and \`refresh\_per\_pass\`. Default: none. |  |
| ` clamp_indirect ` | ` number \| null ` | No | GPU: cap each contribution from the first bounce on at this value, from 0.000001 to 1000000, keeping its hue. Biased. Without \`progressive: true\`, only \`null\`. Default: none. |  |
| ` denoise ` | ` boolean ` | No | GPU: denoise the image. Without \`progressive: true\`, only \`false\`. Default: false. | default: ` false ` |
| ` denoise_diagnostics ` | ` boolean ` | No | GPU: keep the denoiser's guide mask, for \`render.export\` with \`format: denoise\_mask\`. Default: false. | default: ` false ` |
| ` denoise_settings ` | ` object ` | No | GPU: the denoiser's \`passes\` (1 to 3), \`strength\` (0 to 1), \`firefly\_suppression\` and \`optical\_filter\`. |  |
| ` environment ` | ` object \| null ` | No | Without \`progressive\`: a CPU HDR environment, with \`integrator: raytrace\`: \`\{path, expected\_sha256?, rotation\_radians?, intensity?, samples?\}\` for a file or \`\{resource, rotation\_radians?, intensity?, samples?\}\` for an HDR saved in the design. With \`progressive: true\`: a GPU environment, by \`kind\`: \`\{kind: builtin\_hdr, id, rotation\_rad?, intensity?\}\`, \`\{kind: hdr, path, expected\_sha256?, rotation\_rad?, intensity?, assume\_linear\_srgb?\}\`, \`\{kind: embedded\_hdr, resource, rotation\_rad?, intensity?, assume\_linear\_srgb?\}\` or \`\{kind: sky, gradient?, rotation\_rad?, intensity?\}\`. An HDR's \`resource\` and \`expected\_sha256\` are its SHA-256, 64 lowercase hex digits. Default: none. |  |
| ` experimental_executor ` | ` string \| null ` | No | Explicitly select the experimental Wavefront V2 image executor for a progressive request or saved gpu\_path job. Saved options are authoritative. Never saved; no fallback. | enum: ` ["wavefront_v2", null] ` |
| ` finishing ` | ` object ` | No | GPU: creative finishing, as Regrade Linear Master's \`presentation\` takes it: \`looks\`, \`photographic\`, \`bloom\`, \`rgb\_gain\`, \`contrast\`, \`saturation\` and \`vignette\`. Default: none. |  |
| ` integrator ` | ` string ` | No | \`raster\` or \`raytrace\` (CPU ray tracing, in a build with it). With \`progressive: true\`, only \`raster\`. Default: raster. | default: ` "raster" `; enum: ` ["raster", "raytrace"] ` |
| ` led_samples ` | ` integer \| null ` | No | CPU only: the samples for the whole LED strip: 1, 4, 16 or 64. Needs \`led\_strip\`. Default: 16. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` led_strip ` | ` object \| null ` | No | CPU only, with \`integrator: raytrace\`: a continuous LED strip, a rectangle in world mm (\`center\_mm\`, \`length\_mm\`, \`width\_mm\`, \`length\_axis\`, \`width\_axis\`, \`color\`, \`intensity\`), lit as area lights. |  |
| ` lens ` | ` object \| null ` | No | GPU: a thin lens, \`\{aperture\_radius\_mm, focus\_distance\_mm\}\`. Default: none, a pinhole camera. |  |
| ` lighting ` | ` object \| null ` | No | GPU: studio lighting in place of the implicit studio. Default: none. |  |
| ` linear_exr ` | ` boolean ` | No | GPU: keep the raw linear FLOAT32 master, for \`render.export\` with \`format: exr\`. Default: false. | default: ` false ` |
| ` max_depth ` | ` integer \| null ` | No | GPU: the most bounces, from 1 to 64. Without \`progressive: true\`, only \`null\`. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` metal_energy_compensation ` | ` boolean ` | No | GPU: restore the energy rough isotropic metals lose. Default: false. | default: ` false ` |
| ` nested_media ` | ` boolean ` | No | GPU: trace strictly nested solids (glass in glass, an air bubble) as nested media. Default: false. | default: ` false ` |
| ` progressive ` | ` boolean ` | No | \`true\`: the GPU form, rendered progressively by the GPU path tracer; the keys marked GPU apply. \`false\` or left out: the runtime form, for the raster executor or, with \`integrator: raytrace\`, the CPU ray tracer. Default: false. | default: ` false ` |
| ` raytrace ` | ` object \| null ` | No | Without \`progressive\`: the CPU ray tracer's options (lights, reflections, \`path\`, \`progressive\` sampling, \`output\`, \`budget\` and others; see docs/render-jobs.md), with \`integrator: raytrace\`. With \`progressive: true\`: the GPU's \`dielectrics\`, \`clear\_coats\` and \`textures\` overrides, each a list. |  |
| ` replace ` | ` boolean ` | No | Render Image: cancel the design's active and waiting render jobs before this one starts. Check Render Request ignores it. Default: false. | default: ` false ` |
| ` samples ` | ` integer \| null ` | No | GPU: samples per pixel, from 1 to 65536. Without \`progressive: true\`, only \`null\`. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` seed ` | ` integer \| null ` | No | GPU: the random seed. Without \`progressive: true\`, only \`null\`. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` settings ` | ` object \| null ` | No | A whole render setup, as \`render.settings.get\` gives one, used without saving it; a setup with a \`job\` as for \`setup\`. Not with \`setup\`. Without either: the default setup, seen from the current camera or fitted to the product. |  |
| ` setup ` | ` string \| null ` | No | A saved render setup, by name. A setup with a saved \`job\` decides the method and its options, and only \`replace\` and \`studio\_weights\` may come with it (\`studio\_weights\` only where its method takes them). Not with \`settings\`. |  |
| ` studio_weights ` | ` array \| null ` | No | Three visibility weights, each from 0 to 1, for the studio's sources: with the raster executor, or on the GPU with its implicit studio (no \`lighting\` and no environment). Never saved. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` supersampling ` | ` integer \| null ` | No | GPU: 1 or 2. At 2 the image is traced at twice the width and height and averaged down. Default: 1. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` texture_filtering ` | ` boolean ` | No | GPU: filter surface maps by the ray's footprint (mip levels and bounded anisotropy). Default: false, which samples the finest level bilinearly. | default: ` false ` |
| ` tone_map ` | ` string \| null ` | No | GPU: the tone response, \`reinhard\` or \`aces\_fitted\`. Default: reinhard. | enum: ` ["reinhard", "aces_fitted", null] ` |
| ` transmission_samples ` | ` integer \| null ` | No | GPU: 1, 2 or 4 strata for the first Fresnel branch. Default: 1. | minimum: ` 0 `; maximum: ` 4294967295 ` |
| ` transparent_background ` | ` boolean ` | No | Leave the background transparent. Default: false. | default: ` false ` |
| ` volume ` | ` object \| null ` | No | GPU: one homogeneous medium: \`min\_mm\`, \`max\_mm\`, \`extinction\_per\_mm\` (0 to 1000), \`scattering\_albedo\` \[r, g, b\] and \`anisotropy\` (-0.95 to 0.95). Default: none. |  |


### Structure: ` aging `

- ` Array item ` — ` object `

### Structure: ` studio_weights `

- ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 1 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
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
  ],
  "description": "An image request. With `progressive: true` it is the GPU form, without it the runtime form; each refuses the other form's keys. Render Image captures the product and queues a job; Check Render Request checks the request and estimates its cost without queuing anything. Neither changes the design.",
  "not": {
    "properties": {
      "settings": {
        "not": {
          "type": "null"
        }
      },
      "setup": {
        "not": {
          "type": "null"
        }
      }
    },
    "required": [
      "setup",
      "settings"
    ]
  },
  "properties": {
    "adaptive": {
      "description": "GPU: adaptive sampling: `pilot_samples`, `min_samples`, `relative_error`, `absolute_error` and `coverage_error`. Default: none, the same samples for every pixel.",
      "type": [
        "object",
        "null"
      ]
    },
    "aging": {
      "description": "Aging layers for the bodies, at most 8: with `integrator: raytrace` on the CPU, or on the GPU with `progressive: true`; the raster executor refuses them. Default: none.",
      "items": {
        "type": "object"
      },
      "maxItems": 8,
      "type": "array"
    },
    "backdrop": {
      "description": "GPU: a gradient behind the product, as Regrade Linear Master's `presentation` takes it. Default: none.",
      "type": [
        "object",
        "null"
      ]
    },
    "caustics": {
      "description": "GPU: photon caustics: `photons`, `radius_mm`, `max_depth`, `seed` and the optional `area_lights`, `environment`, `guided_emission` and `refresh_per_pass`. Default: none.",
      "type": [
        "object",
        "null"
      ]
    },
    "clamp_indirect": {
      "description": "GPU: cap each contribution from the first bounce on at this value, from 0.000001 to 1000000, keeping its hue. Biased. Without `progressive: true`, only `null`. Default: none.",
      "type": [
        "number",
        "null"
      ]
    },
    "denoise": {
      "default": false,
      "description": "GPU: denoise the image. Without `progressive: true`, only `false`. Default: false.",
      "type": "boolean"
    },
    "denoise_diagnostics": {
      "default": false,
      "description": "GPU: keep the denoiser's guide mask, for `render.export` with `format: denoise_mask`. Default: false.",
      "type": "boolean"
    },
    "denoise_settings": {
      "description": "GPU: the denoiser's `passes` (1 to 3), `strength` (0 to 1), `firefly_suppression` and `optical_filter`.",
      "type": "object"
    },
    "environment": {
      "description": "Without `progressive`: a CPU HDR environment, with `integrator: raytrace`: `{path, expected_sha256?, rotation_radians?, intensity?, samples?}` for a file or `{resource, rotation_radians?, intensity?, samples?}` for an HDR saved in the design. With `progressive: true`: a GPU environment, by `kind`: `{kind: builtin_hdr, id, rotation_rad?, intensity?}`, `{kind: hdr, path, expected_sha256?, rotation_rad?, intensity?, assume_linear_srgb?}`, `{kind: embedded_hdr, resource, rotation_rad?, intensity?, assume_linear_srgb?}` or `{kind: sky, gradient?, rotation_rad?, intensity?}`. An HDR's `resource` and `expected_sha256` are its SHA-256, 64 lowercase hex digits. Default: none.",
      "type": [
        "object",
        "null"
      ]
    },
    "experimental_executor": {
      "description": "Explicitly select the experimental Wavefront V2 image executor for a progressive request or saved gpu_path job. Saved options are authoritative. Never saved; no fallback.",
      "enum": [
        "wavefront_v2",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "finishing": {
      "description": "GPU: creative finishing, as Regrade Linear Master's `presentation` takes it: `looks`, `photographic`, `bloom`, `rgb_gain`, `contrast`, `saturation` and `vignette`. Default: none.",
      "type": "object"
    },
    "integrator": {
      "default": "raster",
      "description": "`raster` or `raytrace` (CPU ray tracing, in a build with it). With `progressive: true`, only `raster`. Default: raster.",
      "enum": [
        "raster",
        "raytrace"
      ],
      "type": "string"
    },
    "led_samples": {
      "description": "CPU only: the samples for the whole LED strip: 1, 4, 16 or 64. Needs `led_strip`. Default: 16.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "led_strip": {
      "description": "CPU only, with `integrator: raytrace`: a continuous LED strip, a rectangle in world mm (`center_mm`, `length_mm`, `width_mm`, `length_axis`, `width_axis`, `color`, `intensity`), lit as area lights.",
      "type": [
        "object",
        "null"
      ]
    },
    "lens": {
      "description": "GPU: a thin lens, `{aperture_radius_mm, focus_distance_mm}`. Default: none, a pinhole camera.",
      "type": [
        "object",
        "null"
      ]
    },
    "lighting": {
      "description": "GPU: studio lighting in place of the implicit studio. Default: none.",
      "type": [
        "object",
        "null"
      ]
    },
    "linear_exr": {
      "default": false,
      "description": "GPU: keep the raw linear FLOAT32 master, for `render.export` with `format: exr`. Default: false.",
      "type": "boolean"
    },
    "max_depth": {
      "description": "GPU: the most bounces, from 1 to 64. Without `progressive: true`, only `null`.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "metal_energy_compensation": {
      "default": false,
      "description": "GPU: restore the energy rough isotropic metals lose. Default: false.",
      "type": "boolean"
    },
    "nested_media": {
      "default": false,
      "description": "GPU: trace strictly nested solids (glass in glass, an air bubble) as nested media. Default: false.",
      "type": "boolean"
    },
    "progressive": {
      "default": false,
      "description": "`true`: the GPU form, rendered progressively by the GPU path tracer; the keys marked GPU apply. `false` or left out: the runtime form, for the raster executor or, with `integrator: raytrace`, the CPU ray tracer. Default: false.",
      "type": "boolean"
    },
    "raytrace": {
      "description": "Without `progressive`: the CPU ray tracer's options (lights, reflections, `path`, `progressive` sampling, `output`, `budget` and others; see docs/render-jobs.md), with `integrator: raytrace`. With `progressive: true`: the GPU's `dielectrics`, `clear_coats` and `textures` overrides, each a list.",
      "type": [
        "object",
        "null"
      ]
    },
    "replace": {
      "default": false,
      "description": "Render Image: cancel the design's active and waiting render jobs before this one starts. Check Render Request ignores it. Default: false.",
      "type": "boolean"
    },
    "samples": {
      "description": "GPU: samples per pixel, from 1 to 65536. Without `progressive: true`, only `null`.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "seed": {
      "description": "GPU: the random seed. Without `progressive: true`, only `null`.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "settings": {
      "description": "A whole render setup, as `render.settings.get` gives one, used without saving it; a setup with a `job` as for `setup`. Not with `setup`. Without either: the default setup, seen from the current camera or fitted to the product.",
      "type": [
        "object",
        "null"
      ]
    },
    "setup": {
      "description": "A saved render setup, by name. A setup with a saved `job` decides the method and its options, and only `replace` and `studio_weights` may come with it (`studio_weights` only where its method takes them). Not with `settings`.",
      "type": [
        "string",
        "null"
      ]
    },
    "studio_weights": {
      "description": "Three visibility weights, each from 0 to 1, for the studio's sources: with the raster executor, or on the GPU with its implicit studio (no `lighting` and no environment). Never saved.",
      "items": {
        "maximum": 1,
        "minimum": 0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "supersampling": {
      "description": "GPU: 1 or 2. At 2 the image is traced at twice the width and height and averaged down. Default: 1.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "texture_filtering": {
      "default": false,
      "description": "GPU: filter surface maps by the ray's footprint (mip levels and bounded anisotropy). Default: false, which samples the finest level bilinearly.",
      "type": "boolean"
    },
    "tone_map": {
      "description": "GPU: the tone response, `reinhard` or `aces_fitted`. Default: reinhard.",
      "enum": [
        "reinhard",
        "aces_fitted",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "transmission_samples": {
      "description": "GPU: 1, 2 or 4 strata for the first Fresnel branch. Default: 1.",
      "maximum": 4294967295,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "transparent_background": {
      "default": false,
      "description": "Leave the background transparent. Default: false.",
      "type": "boolean"
    },
    "volume": {
      "description": "GPU: one homogeneous medium: `min_mm`, `max_mm`, `extinction_per_mm` (0 to 1000), `scattering_albedo` [r, g, b] and `anisotropy` (-0.95 to 0.95). Default: none.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "title": "RenderRequest",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What Render Image (\`render.start\`) returns: the queued job's status, as Render Progress gives it for a job, without the shot queue.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | [` JobFailure `](#output-json-schema-type-jobfailure) \| ` null ` | Yes | Why it failed, or \`null\`. |  |
| ` frame ` | [` Frame `](#output-json-schema-type-frame) \| ` null ` | Yes | Its finished image, or \`null\` until it completes. |  |
| ` job ` | [` RenderJob `](#output-json-schema-type-renderjob) | Yes |  |  |
| ` preview_retention_skips ` | ` integer ` | Yes | Preview passes left out because both preview images were still in use. The final image is complete all the same. | minimum: ` 0 `; format: ` "uint32" ` |
| ` progress ` | [` JobProgress `](#output-json-schema-type-jobprogress) | Yes |  |  |
| ` request ` | ` object ` | Yes | The image request it runs, as the render crate gives it. |  |
| ` resolved ` | ` object ` | Yes | The backend and executor the request resolved to, and their limits. |  |
| ` scene_generation ` | ` integer ` | Yes | The design revision its scene was captured from. | minimum: ` 0 `; format: ` "uint64" ` |
| ` textures ` | ` object \| null ` | Yes | The textures it uploaded, or \`null\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` ignored_controls ` | ` array \| null ` | No | For a runtime request: the setup's controls the raster image executor leaves out (\`exposure\_ev\`, \`environment\_rotation\`, \`environment\_intensity\`, those not at their neutral value), as in Check Render Request. Left out for a GPU request. |  |
| ` options ` | ` object \| null ` | No | Its options, as the render crate gives them. Left out for a job that takes none: a CPU ray-traced or raster job, whose settings are in \`request\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` replaced ` | ` array ` of ([` RenderJob `](#output-json-schema-type-renderjob)) | No | Jobs cancelled by this start's replacement request. Omitted if none were replaced. |  |


### Structure: ` error `

- ` anyOf 1 ` — [` JobFailure `](#output-json-schema-type-jobfailure)
- ` anyOf 2 ` — ` null `

### Structure: ` frame `

- ` anyOf 1 ` — [` Frame `](#output-json-schema-type-frame)
- ` anyOf 2 ` — ` null `

### Structure: ` ignored_controls `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` replaced `

- ` Array item ` — [` RenderJob `](#output-json-schema-type-renderjob)

### Referenced types

#### Output JSON Schema type Frame

` object `

A finished image.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` alpha ` | ` string ` | Yes | Its PNG's alpha: \`straight\`. |  |
| ` backend ` | ` string ` | Yes | The render backend and executor that made it (\`builtin\`, \`cpu-raytrace\`, …). |  |
| ` encoding ` | ` string ` | Yes | Its PNG's colour encoding: \`srgb\`. |  |
| ` executor ` | ` string ` | Yes |  |  |
| ` height ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` job ` | [` RenderJob `](#output-json-schema-type-renderjob) | Yes | The job that made it. |  |
| ` png_bytes ` | ` integer ` | Yes | The length of its PNG, in bytes. | minimum: ` 0 `; format: ` "uint64" ` |
| ` png_sha256 ` | ` string ` | Yes | The SHA-256 of its PNG, in lowercase hex. |  |
| ` scene_generation ` | ` integer ` | Yes | The design revision its scene was captured from. | minimum: ` 0 `; format: ` "uint64" ` |
| ` width ` | ` integer ` | Yes | Its size, in pixels. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JobFailure

` object `

Why a job failed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` code ` | ` string ` | Yes | The kind of failure, in snake\_case: \`invalid\_request\`, \`limit\_exceeded\`, \`cancelled\`, \`not\_completed\` and others. |  |
| ` message ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JobPhase

` string `

Where a job is. It has finished once \`cancelled\`, \`completed\` (its image is done) or \`failed\` (see \`error\`). enum: ` ["queued", "preparing", "running", "encoding", "cancelling", "cancelled", "completed", "failed"] `


#### Output JSON Schema type JobProgress

` object `

A job's progress.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` done ` | ` integer ` | Yes | The work done, of \`total\`, in the job's own units (passes or tiles). | minimum: ` 0 `; format: ` "uint64" ` |
| ` phase ` | [` JobPhase `](#output-json-schema-type-jobphase) | Yes |  |  |
| ` total ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RenderJob

` object `

A render job, exactly as \`render.start\` returned it. It belongs to the open design: a job of another design, or of this one before it was opened again, is refused.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` generation ` | ` integer ` | Yes | The job's render generation. | minimum: ` 0 ` |
| ` serial ` | ` integer ` | Yes | The job's number among that design's jobs. | minimum: ` 0 ` |
| ` session ` | ` integer ` | Yes | The open design's render identity. | minimum: ` 0 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Frame": {
      "description": "A finished image.",
      "properties": {
        "alpha": {
          "description": "Its PNG's alpha: `straight`.",
          "type": "string"
        },
        "backend": {
          "description": "The render backend and executor that made it (`builtin`, `cpu-raytrace`, …).",
          "type": "string"
        },
        "encoding": {
          "description": "Its PNG's colour encoding: `srgb`.",
          "type": "string"
        },
        "executor": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "height": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "job": {
          "$ref": "#/$defs/RenderJob",
          "description": "The job that made it."
        },
        "png_bytes": {
          "description": "The length of its PNG, in bytes.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "png_sha256": {
          "description": "The SHA-256 of its PNG, in lowercase hex.",
          "type": "string"
        },
        "scene_generation": {
          "description": "The design revision its scene was captured from.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "width": {
          "description": "Its size, in pixels.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "job",
        "scene_generation",
        "backend",
        "executor",
        "width",
        "height",
        "encoding",
        "alpha",
        "png_bytes",
        "png_sha256"
      ],
      "type": "object"
    },
    "JobFailure": {
      "description": "Why a job failed.",
      "properties": {
        "code": {
          "description": "The kind of failure, in snake_case: `invalid_request`, `limit_exceeded`, `cancelled`,\n`not_completed` and others.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "type": "string"
        }
      },
      "required": [
        "code",
        "message"
      ],
      "type": "object"
    },
    "JobPhase": {
      "description": "Where a job is. It has finished once `cancelled`, `completed` (its image is done) or\n`failed` (see `error`).",
      "enum": [
        "queued",
        "preparing",
        "running",
        "encoding",
        "cancelling",
        "cancelled",
        "completed",
        "failed"
      ],
      "type": "string"
    },
    "JobProgress": {
      "description": "A job's progress.",
      "properties": {
        "done": {
          "description": "The work done, of `total`, in the job's own units (passes or tiles).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "phase": {
          "$ref": "#/$defs/JobPhase"
        },
        "total": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "phase",
        "done",
        "total"
      ],
      "type": "object"
    },
    "RenderJob": {
      "additionalProperties": false,
      "description": "A render job, exactly as `render.start` returned it. It belongs to the open design: a job of another design, or of this one before it was opened again, is refused.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "generation": {
          "description": "The job's render generation.",
          "minimum": 0,
          "type": "integer"
        },
        "serial": {
          "description": "The job's number among that design's jobs.",
          "minimum": 0,
          "type": "integer"
        },
        "session": {
          "description": "The open design's render identity.",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "session",
        "serial",
        "generation"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": true,
  "description": "What Render Image (`render.start`) returns: the queued job's status, as Render Progress gives\nit for a job, without the shot queue.",
  "properties": {
    "error": {
      "anyOf": [
        {
          "$ref": "#/$defs/JobFailure"
        },
        {
          "type": "null"
        }
      ],
      "description": "Why it failed, or `null`."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frame": {
      "anyOf": [
        {
          "$ref": "#/$defs/Frame"
        },
        {
          "type": "null"
        }
      ],
      "description": "Its finished image, or `null` until it completes."
    },
    "ignored_controls": {
      "description": "For a runtime request: the setup's controls the raster image executor leaves out\n(`exposure_ev`, `environment_rotation`, `environment_intensity`, those not at their neutral\nvalue), as in Check Render Request. Left out for a GPU request.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "job": {
      "$ref": "#/$defs/RenderJob"
    },
    "options": {
      "additionalProperties": true,
      "description": "Its options, as the render crate gives them. Left out for a job that takes none: a CPU\nray-traced or raster job, whose settings are in `request`.",
      "type": [
        "object",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "preview_retention_skips": {
      "description": "Preview passes left out because both preview images were still in use. The final image\nis complete all the same.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "progress": {
      "$ref": "#/$defs/JobProgress"
    },
    "replaced": {
      "description": "Jobs cancelled by this start's replacement request. Omitted if none were replaced.",
      "items": {
        "$ref": "#/$defs/RenderJob"
      },
      "type": "array"
    },
    "request": {
      "additionalProperties": true,
      "description": "The image request it runs, as the render crate gives it.",
      "type": "object"
    },
    "resolved": {
      "additionalProperties": true,
      "description": "The backend and executor the request resolved to, and their limits.",
      "type": "object"
    },
    "scene_generation": {
      "description": "The design revision its scene was captured from.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "textures": {
      "additionalProperties": true,
      "description": "The textures it uploaded, or `null`.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "job",
    "scene_generation",
    "progress",
    "error",
    "frame",
    "request",
    "resolved",
    "textures",
    "preview_retention_skips"
  ],
  "title": "RenderStarted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Same request as render.preflight. Captures an immutable product scene and queues a bounded image job. Returns its session-scoped job identity, captured scene_generation and progress. Does not change the design. See docs/render-jobs.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_image",
  "id": "render.start",
  "label": "Render Image",
  "panel": "IMAGE",
  "params": "Same request as render.preflight. Captures an immutable product scene and queues a bounded image job. Returns its session-scoped job identity, captured scene_generation and progress. Does not change the design. See docs/render-jobs.md",
  "ribbon": [],
  "shortcut": "R",
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "RENDER"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
