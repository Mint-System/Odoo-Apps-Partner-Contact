# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import logging
from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

_logger = logging.getLogger(__name__)


class ResPartnerType(models.Model):
    _name = "res.partner.type"
    _description = "Res Partner Type"
    _order = "sequence, id"

    name = fields.Char(required=True, translate=True)
    code = fields.Char(
        required=True,
        help="Technical value stored in res.partner.type. Cannot be changed once used.",
    )
    sequence = fields.Integer(default=10)
    show_in_name = fields.Boolean(
        "Show in Display Name",
        default=True,
        help="Show the type label as name for unnamed child addresses, "
        "like Odoo does for invoice/delivery addresses.",
    )

    _code_uniq = models.Constraint("UNIQUE(code)", "The code must be unique.")

    @api.constrains("code")
    def _check_code(self):
        static = {v for v, _l in self.env["res.partner"]._get_static_type_selection()}
        for rec in self:
            if rec.code in static:
                raise ValidationError(_("Code '%s' is already a built-in type.", rec.code))
            if not rec.code.replace("_", "").isalnum():
                raise ValidationError(_("Code may only contain letters, digits and '_'."))

    def _check_in_use(self, codes):
        Partner = self.env["res.partner"].with_context(active_test=False)
        if Partner.search_count([("type", "in", list(codes))], limit=1):
            raise UserError(_("This type is still used by contacts."))

    def write(self, vals):
        if "code" in vals:
            self._check_in_use(self.mapped("code"))
        return super().write(vals)

    @api.ondelete(at_uninstall=False)
    def _unlink_if_unused(self):
        self._check_in_use(self.mapped("code"))
