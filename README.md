# GHX Theme for Odoo 17 Community

GHX Theme adds an app launcher, a sidebar, a themed login page, light and dark color schemes, and user-selectable chatter placement. It includes per-company accent configuration, auto refresh, list group controls, on-demand list editing and an option to disable quick creation for many2one fields.

## Requirements and installation

Use Odoo 17.0 Community with its standard **web**, **mail** and **base_setup** addons. Add this checkout's root to the server's addons path. Restart Odoo, update the Apps list and install **HEXolution Backend Theme** (`ghx_theme_lite`). It installs **HEXolution Chatter Position** (`ghx_chatter_position`) automatically.

To use only the chatter preference, install `ghx_chatter_position` directly.

## Configuration

Open My Preferences to select a color scheme, sidebar and chatter placement. System color mode follows the browser's color preference. Company settings allow an administrator to set a background and favicon.

## Upgrading

Back up the database and filestore and test the upgrade on a copy. Use the branch for the same Odoo major version. Stop the Odoo service while the upgrade runs and execute:

```sh
odoo-bin -c <config> -d <database> -u ghx_chatter_position,ghx_theme_lite --stop-after-init
```

Restart the service after the command succeeds. Reopen the web client and check the launcher, chatter and color preference. A major-version migration needs a separate Odoo database migration. Switching branches does not migrate a database.

## Limitations

This theme targets the Community web client. Custom Odoo backend themes or addons that replace the same web templates may require compatibility changes.

## Licensing and support

The add-ons are distributed under LGPL-3 (see [licenses/LGPL-3.txt](licenses/LGPL-3.txt)). The [MIT notice](LICENSE) covers original GHX repository material. See [NOTICE](NOTICE) and [ATTRIBUTION.md](ATTRIBUTION.md) for upstream credits. HEXolution DX maintains the adaptation. For support and private security reports, email support@hex-solution.com. Include the Odoo version, addon version and reproduction steps. Remove credentials and customer data.
