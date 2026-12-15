# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0).

from odoo import fields, models


class AccountAnalyticLine(models.Model):
    """Extend timesheet line to include a demonstration note field."""

    _inherit = "account.analytic.line"

    demo_note = fields.Char(
        string="Demo Note",
        help="A demonstration note associated with this timesheet entry.",
    )
