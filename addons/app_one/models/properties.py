from odoo import models , fields , api 
from odoo.exceptions import ValidationError

class Property(models.Model):
    _name = 'property'
    
    _description = "Property Listing"

    name = fields.Char(string="Name"   , required=True)
    description = fields.Text(string="Description")
    postcode = fields.Char(string="Postcode")
    date_availability = fields.Date(string="Date Availability")
    expected_price = fields.Float(string="Expected Price")
    selling_price = fields.Float(string="Selling Price")
    bedrooms = fields.Integer(string="Bedrooms")
    living_area = fields.Integer(string="Living Area")
    facades = fields.Integer(string="Facades")
    garage = fields.Boolean(string="Garage")
    garden = fields.Boolean(string="Garden")
    garden_area = fields.Integer(string="Garden Area")
    garden_orientation = fields.Selection(
        selection=[
            ("north", "North"),
            ("south", "South"),
            ("east", "East"),
            ("west", "West"),
        ],
        string="Garden Orientation",
    )


    _sql_constraints = [
        ('unique_name', 'UNIQUE(name)', 'This name already exists.'),
    ]
    @api.constrains('postcode')
    def _check_postcode(self):
        for rec in self:
            if not rec.postcode or not rec.postcode.strip():
                raise ValidationError("Please enter a valid postcode.")
