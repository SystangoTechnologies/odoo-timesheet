# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0).

from odoo import fields, models


class AccountAnalyticLine(models.Model):
    """Extend timesheet line to include a stack note field."""

    _inherit = "account.analytic.line"

    stack_note = fields.Char(
        string="Stack Note",
        help="A note associated with this timesheet entry for stacking tests.",
    )
