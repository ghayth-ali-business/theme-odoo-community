from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    ghx_home_background = fields.Image(related='company_id.ghx_home_background', readonly=False)
    ghx_favicon = fields.Image(
        related='company_id.ghx_favicon', readonly=False, string='Backend Favicon')
