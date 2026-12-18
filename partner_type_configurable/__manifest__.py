# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Partner Type Configurable",
    "summary": """
        Add configurable values to the partner address type selection.
    """,
    "author": "Mint System GmbH",
    "website": "https://www.mint-system.ch/",
    "category": "Repository",
    "development_status": "Production/Stable",
    "version": "20.0.1.0.0",
    "license": "AGPL-3",
    "depends": ["contacts", "partner_type_sale"],
    "data": [
        "security/ir.access.csv",
        "views/res_partner_type.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "partner_type_configurable/static/src/js/partner_type_cache_service.js",
        ],
    },
    "installable": True,
    "application": False,
    "auto_install": False,
    "images": ["images/screen.png"],
    
}
