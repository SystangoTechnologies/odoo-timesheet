# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0).

from odoo.tests.common import TransactionCase


class TestStackNote(TransactionCase):
    """Test stack_note field behaviour on account.analytic.line."""

    def test_stack_note_assigned_and_empty(self):
        """Verify timesheet line with stack note and default empty value."""
        line_with_note = self.env["account.analytic.line"].create(
            {
                "name": "Timesheet entry with stack note",
                "stack_note": "Important stack note",
            }
        )
        self.assertEqual(line_with_note.stack_note, "Important stack note")

        line_without_note = self.env["account.analytic.line"].create(
            {
                "name": "Timesheet entry without stack note",
            }
        )
        self.assertFalse(line_without_note.stack_note)
