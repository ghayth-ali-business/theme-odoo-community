# Odoo Community theme

The HEXolution DX backend theme for Odoo Community, published by [HEXolution DX](https://hex-solution.com/). One branch line per Odoo version, 16 to 20.

## Modules

| Module | What it does |
|---|---|
| `ghx_theme_lite` | HEXolution Backend Theme: the plum and teal look, a home page that lists every app, a real dark mode (Light, Dark or System per user), a matching login page, an apps sidebar, a clearer chatter, full screen dialogs, a refresh button and remembered list column widths |
| `ghx_chatter_position` | Each user chooses where the chatter sits on a form: automatic, below the form or beside it. Required by `ghx_theme_lite` |

Both modules are licensed under LGPL-3 (see each module's `LICENSE` and `NOTICE`). `ghx_theme_lite` is adapted from `om_theme_lite` by Odoo Mates.

## Branches

| Role | Pattern | Example |
|---|---|---|
| Live | `Production/<major>.0` | `Production/20.0` |
| Staging | `Staging/<major>.0-stg` | `Staging/20.0-stg` |
| Integration | `Integration/<major>.0-int` | `Integration/20.0-int` |
| Task | `Development/<major>.0-<task>` | `Development/20.0-ghx-theme` |
| Saved live version | `Release/<major>-v<version>` | created before each promotion to Production |

Versions 16.0 to 20.0 each have Production, Integration, Staging and `Development/<major>.0-initialize-repo`. Flow: Development, then Integration, then Staging (tested on the server), then Production. The default branch is `Production/20.0`.

## Installing

Clone the branch for your Odoo version, add the repo folder to Odoo's add-ons path, restart Odoo, update the apps list and install `ghx_theme_lite` (it installs `ghx_chatter_position` with it).
