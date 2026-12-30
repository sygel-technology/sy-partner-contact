# Copyright 2026 Alberto Martínez <alberto.martinez@sygel.es>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Partner Personal vat",
    "summary": "Add a personal tax ID number to individual contacts",
    "version": "18.0.1.0.0",
    "category": "Contacts",
    "author": "Sygel",
    "website": "https://github.com/sygel-technology/sy-partner-contact",
    "license": "AGPL-3",
    "application": False,
    "installable": True,
    "depends": ["partner_contact_personal_information_page"],
    "data": ["views/res_partner_view.xml"],
}
