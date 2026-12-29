from odoo import models, fields, api

class WizardState(models.TransientModel):
    _name = "wizard.state"
    _description = "Wizard State"

    property_id = fields.Many2one('property')
    state = fields.Selection([
        ("draft", "Draft"),
        ("pending", "Pending"),
        ("sold", "Sold"),
    ], string="State")

    reason = fields.Char(string='Reason')

    def action_confirm(self):
        for rec in self:
            if rec.property_id and rec.property_id.state == 'closed' :
                rec.property_id.state = rec.state
                rec.property_id.check_change_state('closed' , rec.state)

        