import logging

from odoo import _, fields, models

_logger = logging.getLogger(__name__)


class ResPartner(models.Model):
    _inherit = "res.partner"

    type = fields.Selection(
        selection_add=[("sale", "Sale Contact Address")],
        ondelete={"sale": "set default"},
    )

    @property
    def _complete_name_displayed_types(self):
        return super()._complete_name_displayed_types + ("sale",)

    def _compute_type_address_label(self):
        super()._compute_type_address_label()
        for partner in self.filtered(lambda p: p.type == "sale"):
            partner.type_address_label = self.env._("Sale Contact Address")

    def _avatar_get_placeholder_path(self):
        if self.type == "sale":
            return "partner_type_sale/static/img/sale.png"
        return super()._avatar_get_placeholder_path()
