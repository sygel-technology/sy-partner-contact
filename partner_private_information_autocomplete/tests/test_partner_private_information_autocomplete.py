from odoo.tests import Form
from odoo.tests.common import TransactionCase, new_test_user


class TestPartnerPrivateInformationAutocomplete(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        cls.country = cls.env["res.country"].create(
            {
                "name": "Test Country",
                "code": "TestC",
            }
        )

        cls.state = cls.env["res.country.state"].create(
            {
                "name": "Test State",
                "code": "TS",
                "country_id": cls.country.id,
            }
        )

        cls.city = cls.env["res.city"].create(
            {
                "name": "Test City",
                "state_id": cls.state.id,
                "country_id": cls.country.id,
            }
        )

        cls.zip = cls.env["res.city.zip"].create(
            {
                "name": "12345",
                "city_id": cls.city.id,
                "state_id": cls.state.id,
                "country_id": cls.country.id,
            }
        )

        cls.partner = cls.env["res.partner"].create(
            {
                "name": "Test Partner",
                "private_zip_id": cls.zip.id,
            }
        )
        cls.user_private = new_test_user(
            cls.env,
            login="user_private_info",
            groups="base.group_user,base.group_partner_manager,partner_private_information.group_partner_private_info",
        )
        cls.user_public = new_test_user(
            cls.env,
            login="user_public_info",
            groups="base.group_user,base.group_partner_manager",
        )

    def test_compute_private_zip_id(self):
        self.partner.private_zip = "12345"
        self.partner._compute_private_zip_id()
        self.assertEqual(self.partner.private_zip_id, self.zip)

    def test_compute_private_city_id(self):
        self.partner.private_zip_id = self.zip
        self.partner._compute_private_city_id()
        self.assertEqual(self.partner.private_city_id, self.city)

    def test_compute_private_city(self):
        self.partner.private_zip_id = self.zip
        self.partner._compute_private_city()
        self.assertEqual(self.partner.private_city, self.city.name)

    def test_compute_private_zip(self):
        self.partner.private_zip_id = self.zip
        self.partner._compute_private_zip()
        self.assertEqual(self.partner.private_zip, self.zip.name)

    def test_compute_private_country_id(self):
        self.partner.private_zip_id = self.zip
        self.partner._compute_private_country_id()
        self.assertEqual(self.partner.private_country_id, self.country)

    def test_compute_private_state_id(self):
        self.partner.private_zip_id = self.zip
        self.partner._compute_private_state_id()
        self.assertEqual(self.partner.private_state_id, self.state)

    def test_private_address_fields(self):
        address_fields = self.partner._private_address_fields()
        self.assertIn("private_zip_id", address_fields)
        self.assertIn("private_city_id", address_fields)
        self.assertIn("private_street", address_fields)

    def test_public_address_fields(self):
        address_fields = self.partner._address_fields()
        formatting_fields = self.partner._formatting_address_fields()
        self.assertNotIn("private_zip_id", address_fields)
        self.assertNotIn("private_city_id", address_fields)
        self.assertNotIn("private_zip_id", formatting_fields)
        self.assertNotIn("private_city_id", formatting_fields)

    def test_update_public_address_without_private_permissions(self):
        partner = self.partner.with_user(self.user_public)
        with Form(partner) as form:
            form.street = "Public Street"
        self.assertEqual(partner.street, "Public Street")
        self.assertIn("Public Street", partner.contact_address)

    def test_private_address_autocomplete_with_permissions(self):
        partner = self.partner.with_user(self.user_private)
        partner = partner.create({"name": "Test Private Partner"})
        with Form(partner) as form:
            form.private_zip_id = self.zip
        self.assertEqual(partner.private_zip_id, self.zip)
        self.assertEqual(partner.private_city_id, self.city)
        self.assertEqual(partner.private_zip, self.zip.name)
        self.assertEqual(partner.private_city, self.city.name)
        self.assertEqual(partner.private_country_id, self.country)
        self.assertEqual(partner.private_state_id, self.state)

    def test_update_private_address(self):
        partner = self.partner.with_user(self.user_private)
        partner = partner.create({"name": "Test Private Partner"})
        partner.update_private_address(
            {
                "private_zip_id": self.zip.id,
                "street": "Public Street",
            }
        )
        self.assertEqual(partner.private_zip_id, self.zip)
        self.assertEqual(partner.private_city_id, self.city)
        self.assertEqual(partner.private_zip, self.zip.name)
        self.assertFalse(partner.street)
