from odoo import models, fields, api
import logging
_logger = logging.getLogger(__name__)

class Owner(models.Model):
    _name = 'owner'
    _description = 'Owners'

    name = fields.Char(required=True , string='Name')
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    property_ids = fields.One2many('property', 'owner_id', string='Properties')
    property_count = fields.Integer(
        string="Properties",
        compute="_compute_property_count"
    )

    @api.depends()
    def _compute_property_count(self):
        for rec in self:
            if rec.id:
                rec.property_count = self.env['property'].search_count([
                    ('owner_id', '=', rec.id)
                ])
            else:
                rec.property_count = 0

    def action_get_property_for_owner(self):
        self.ensure_one()
        return {
            'name': 'Properties',
            'type': 'ir.actions.act_window',
            'res_model': 'property',
            'view_mode': 'tree,form',
            'domain': [('owner_id', '=', self.id)],
            'context': {'default_owner_id': self.id},
        }


    def action_get_property_for_owner(self):
        num_properties = self.env['property'].search_count([('owner_id', '=', self.id)])
        _logger.info("Number of properties: %s", num_properties)
        return num_properties
        #  , {
        #     'name': 'Properties',
        #     'type': 'ir.actions.act_window',
        #     'res_model': 'property',
        #     'view_mode': 'tree,form',
        #     'domain': [('owner_id', '=', self.id)],
        # }, num_properties