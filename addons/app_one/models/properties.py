from odoo import models , fields , api 
import base64
from odoo.exceptions import ValidationError
import logging
_logger = logging.getLogger(__name__)

class Property(models.Model):
    _name = 'property'
    _description = "Property"
    _inherit = ['mail.thread' , 'mail.activity.mixin']

    name = fields.Char(string="Name", required=True)
    ref = fields.Char(default='New', string='Ref', readonly=True)
    barcode_img = fields.Binary(string="Barcode", compute="_compute_barcode_img")
    owner_id = fields.Many2one('owner', string="Owner")
    description = fields.Text(string="Description")
    postcode = fields.Char(string="Postcode")
    date_availability = fields.Date(string="Date Availability")
    expected_date = fields.Date('Expected Date')
    expected_price = fields.Float(string="Expected Price")
    selling_price = fields.Float(string="Selling Price")
    is_late = fields.Boolean(string='Is Late')
    active = fields.Boolean(default=True)
    diff = fields.Integer(compute='_compute_diff' ,store=1)
    bedrooms = fields.Integer(string="Bedrooms")
    living_area = fields.Integer(string="Living Area")
    facades = fields.Integer(string="Facades")
    garage = fields.Boolean(string="Garage")
    garden = fields.Boolean(string="Garden")
    garden_area = fields.Integer(string="Garden Area")
    line_ids = fields.One2many('property.line' , 'line_id')
    garden_orientation = fields.Selection(
        selection=[
            ("north", "North"),
            ("south", "South"),
            ("east", "East"),
            ("west", "West"),
        ],
        string="Garden Orientation",
    )
    state = fields.Selection(
        selection=[
            ('draft', 'Draft'),
            ('pending' , 'Pending'),
            ('sold' , 'Sold'),
            ('closed' , 'Closed')
            ], string='State' , default='draft')

 # validation name on level database
    _sql_constraints = [
        ('unique_name', 'UNIQUE(name)', 'This name already exists.'),
    ]
# validation postcode on level model or logic or application
    @api.constrains('postcode')
    def _check_postcode(self):
        for rec in self:
            if not rec.postcode or not rec.postcode.strip():
                raise ValidationError("Please enter a valid postcode.")
                
    @api.depends('ref')
    def _compute_barcode_img(self):
        for rec in self:
            if rec.ref and rec.ref != 'New':
                
                barcode = self.env['ir.actions.report'].barcode(
                    'Code128', rec.ref, width=600, height=100, humanreadable=1
                )
                rec.barcode_img = base64.b64encode(barcode)
            else:
                rec.barcode_img = False

    def action_draft(self):
        for pty in self:
            pty.check_change_state(pty.state, 'draft')
            pty.state = 'draft'

    def action_pending(self):
        for pty in self:

            pty.check_change_state(pty.state, 'pending')
            pty.state = 'pending'

    def action_sold(self):
        for pty in self:
            pty.check_change_state(pty.state, 'sold')
            pty.state = 'sold'

    def action_closed(self):
        for pty in self:
            pty.check_change_state(pty.state, 'closed')
            pty.state = 'closed'
            
    def check_expected_selling_date(self):
        properties_ids = self.search([])
        _logger.info('============== inside ================')
        for rec in properties_ids :
            if rec.expected_date and rec.expected_date < fields.Date.today():
                rec.is_late = True
                _logger.info('============== inside ================')

    @api.depends('selling_price' , 'expected_price')
    def _compute_diff(self):
            for pty in self:
                pty.diff = pty.expected_price - pty.selling_price
    
    @api.constrains('garden', 'garden_orientation' , 'garden_area')
    def _check_garden_orientation(self):
        for pty in self:
            if pty.garden and not pty.garden_orientation:
                raise ValidationError("Please enter a Garden Orientation.")
            if pty.garden and not pty.garden_area:
                raise ValidationError("Please enter a Garden Area.")

    def action_open_wizard_change(self):
        action = self.env['ir.actions.actions']._for_xml_id('app_one.wizard_state_action_form')
        action['context'] = {"default_property_id" : self.id}
        return action

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for rec in records:
            if rec.ref == 'New':
                rec.ref = self.env['ir.sequence'].next_by_code('property_seq')
        return records

    def check_change_state(self, old_state, new_state):
        for rec in self:
            rec.env['property.history'].sudo().create({
                'user_id': rec.env.uid,
                'property_id': rec.id,
                'old_state': old_state,
                'new_state': new_state,
                'date_time': fields.Datetime.now(),
            })
            
    def action_get_owner(self):
        # self.ensure_one()
        action = self.env['ir.actions.actions']._for_xml_id('app_one.owner_action_form')
        view_id = self.env.ref('app_one.owner_view_form').id
        action['res_id'] = self.owner_id.id
        action['views'] = [[view_id, 'form']]
        return action

class PropertyLine(models.Model):
      _name = 'property.line'
      _description = 'Property lines'

      line_id = fields.Many2one('property', string='Property')
      area = fields.Float(string='Area')
      des = fields.Char(string='Description')

    