# Copyright 2026 Ángel Rivas <angel.rivas@sygel.es>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "Partner Industry Display Name",
    "summary": "Display the full name and category of the main industry",
    "version": "18.0.1.0.0",
    "category": "Partner Management",
    "author": "Sygel",
    "website": "https://github.com/sygel-technology/sy-partner-contact",
    "depends": [
        "partner_industry_secondary",
    ],
    "data": [
        "views/res_partner_views.xml",
    ],
    "license": "AGPL-3",
    "installable": True,
}
