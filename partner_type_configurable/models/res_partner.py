# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import logging

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.orm.fields import resolve_mro

_logger = logging.getLogger(__name__)


class ResPartner(models.Model):
    _inherit = "res.partner"


    type = fields.Selection(selection="_selection_type")

    @api.model
    def _get_static_type_selection(self):
        """Return the code-defined selection (core + selection_add of other modules).

        The registry field drops ``_base_fields__`` after setup, so the field
        definitions are read from the model's definition classes instead.
        """
        values = {}
        definitions = resolve_mro(self, "type", fields.Selection.__instancecheck__)
        for field in reversed(definitions):
            args = field._args__ or {}
            selection = args.get("selection")
            if isinstance(selection, (list, tuple)):
                values = dict(selection)
            for item in args.get("selection_add") or []:
                if len(item) > 1:
                    values.setdefault(item[0], item[1])
        translated = dict(
            self.env["ir.model.fields"].get_field_selection(self._name, "type")
        )
        return [(key, translated.get(key) or label) for key, label in values.items()]

    @api.model
    def _get_configured_types(self):
        # sudo: the selection must render for every user
        return self.env["res.partner.type"].sudo().search([])

    @api.model
    def _selection_type(self):
        selection = self._get_static_type_selection()
        selection += [(t.code, t.name) for t in self._get_configured_types()]
        return selection

    @property
    def _complete_name_displayed_types(self):
        codes = self._get_configured_types().filtered("show_in_name").mapped("code")
        return super()._complete_name_displayed_types + tuple(codes)

    # The ORM does not validate callable selections on write -> do it here.
    @api.constrains("type")
    def _check_type_value(self):
        allowed = {v for v, _l in self._get_static_type_selection()}
        allowed |= set(self._get_configured_types().mapped("code"))
        for partner in self:
            if partner.type and partner.type not in allowed:
                raise ValidationError(_("Invalid address type: %s", partner.type))

    def _compute_type_address_label(self):
        super()._compute_type_address_label()
        names = {t.code: t.name for t in self._get_configured_types()}
        for partner in self:
            if partner.type in names:
                partner.type_address_label = names[partner.type]
