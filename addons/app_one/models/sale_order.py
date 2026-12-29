from odoo import models, fields, api, _
import base64


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    property_id = fields.Many2one('property')
    barcode_img = fields.Binary(string="Barcode", compute="_compute_barcode_img")

    # def action_confirm(self):
    #     res = super(SaleOrder, self).action_confirm()
    #     return res

    @api.depends('name')
    def _compute_barcode_img(self):
        for rec in self:
            if rec.id and rec.name and rec.name != _('New'):
                try:    
                    barcode = rec.env['ir.actions.report'].barcode(
                        'Code128', rec.name, width=600, height=100, humanreadable=1
                    )
                    rec.barcode_img = base64.b64encode(barcode)
                except ValueError:
                    rec.barcode_img = False
            else:
                rec.barcode_img = False
