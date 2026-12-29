from odoo import models, fields, api

class Building(models.Model):
    _name = 'building'
    _description = 'Building Record'
    _inherit = ['mail.thread' , 'mail.activity.mixin']
    _rec_name = 'code'     

    no = fields.Integer(string='Number')
    code = fields.Char(string='Code')
    des = fields.Char(string='Description')
    active = fields.Boolean(default=True)