# Copyright 2026 Ángel Rivas <angel.rivas@sygel.es>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

# Copyright 2026 Ángel Rivas <angel.rivas@sygel.es>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class ResPartnerIndustry(models.Model):
    _inherit = "res.partner.industry"

    category_name = fields.Char(
        compute="_compute_category_name",
        recursive=True,
    )

    @api.depends("name", "parent_id.category_name")
    @api.depends_context("lang")
    def _compute_category_name(self):
        for industry in self:
            industry.category_name = industry.with_context(
                show_industry_full_name=False,
            ).display_name

    @api.depends("full_name")
    @api.depends_context("lang", "show_industry_full_name")
    def _compute_display_name(self):
        if self.env.context.get("show_industry_full_name"):
            for industry in self:
                industry.display_name = industry.full_name
        else:
            return super()._compute_display_name()
