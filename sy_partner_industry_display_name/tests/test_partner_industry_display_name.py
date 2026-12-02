# Copyright 2026 Ángel Rivas <angel.rivas@sygel.es>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests.common import TransactionCase


class TestPartnerIndustryDisplayName(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        cls.industry_model = cls.env["res.partner.industry"]
        cls.parent_industry = cls.industry_model.create(
            {
                "name": "Technology",
                "full_name": "Technology Sector",
            }
        )
        cls.child_industry = cls.industry_model.create(
            {
                "name": "Software",
                "full_name": "Software Development",
                "parent_id": cls.parent_industry.id,
            }
        )
        cls.partner = cls.env["res.partner"].create(
            {
                "name": "Test Company",
                "is_company": True,
                "industry_id": cls.child_industry.id,
            }
        )

    def test_industry_display_full_name(self):
        self.assertEqual(
            self.parent_industry.with_context(
                show_industry_full_name=True
            ).display_name,
            self.parent_industry.full_name,
        )
        self.assertEqual(
            self.child_industry.with_context(show_industry_full_name=True).display_name,
            self.child_industry.full_name,
        )

    def test_industry_category_name(self):
        self.assertEqual(
            self.parent_industry.category_name,
            "Technology",
        )
        self.assertEqual(
            self.child_industry.category_name,
            "Technology / Software",
        )
        self.assertEqual(
            self.child_industry.with_context(
                show_industry_full_name=True
            ).category_name,
            "Technology / Software",
        )

    def test_partner_industry_category_name(self):
        self.assertEqual(
            self.partner.industry_category_name,
            "Technology / Software",
        )
        self.assertEqual(
            self.partner.industry_category_name,
            self.child_industry.category_name,
        )

    def test_industry_category_translation(self):
        self.env["res.lang"]._activate_lang("es_ES")
        self.parent_industry.with_context(lang="es_ES").name = "Tecnología"
        self.child_industry.with_context(lang="es_ES").name = "Programación"
        self.assertEqual(
            self.parent_industry.with_context(lang="en_US").category_name,
            "Technology",
        )
        self.assertEqual(
            self.parent_industry.with_context(lang="es_ES").category_name,
            "Tecnología",
        )
        self.assertEqual(
            self.child_industry.with_context(lang="en_US").category_name,
            "Technology / Software",
        )
        self.assertEqual(
            self.child_industry.with_context(lang="es_ES").category_name,
            "Tecnología / Programación",
        )
