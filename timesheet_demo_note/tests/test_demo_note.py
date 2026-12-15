# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0).

from odoo.tests.common import TransactionCase


class TestDemoNote(TransactionCase):
    """Test demo_note field behaviour on account.analytic.line."""

    def test_demo_note_assigned_and_empty(self):
        """Verify timesheet line with demo note and default empty value."""
        line_with_note = self.env["account.analytic.line"].create(
            {
                "name": "Timesheet entry with note",
                "demo_note": "Important demo note",
            }
        )
        self.assertEqual(line_with_note.demo_note, "Important demo note")

        line_without_note = self.env["account.analytic.line"].create(
            {
                "name": "Timesheet entry without note",
            }
        )
        self.assertFalse(line_without_note.demo_note)
