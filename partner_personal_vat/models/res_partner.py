# Copyright 2026 Alberto Martínez <alberto.martinez@sygel.es>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    personal_vat = fields.Char(string="Personal VAT", index="btree_not_null")

    @api.onchange("parent_id")
    def _onchange_field(self):
        for rec in self.filtered(lambda rec: not rec.is_company):
            if (
                not rec.is_company
                and rec.parent_id
                and not rec._origin.parent_id
                and rec.vat
                and not rec.personal_vat
            ):
                rec.personal_vat = rec.vat
