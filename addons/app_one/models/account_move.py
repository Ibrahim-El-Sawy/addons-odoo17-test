from odoo import models, fields, api, _
import base64
import logging
logger = logging.getLogger(__name__)



class AccountMove(models.Model):
    _inherit = 'account.move'
    
    barcode_img = fields.Binary(string="Barcode", compute="_compute_barcode_img")

    @api.depends('ref')
    def _compute_barcode_img(self):
            for rec in self:
                if rec.payment_reference and rec.payment_reference != 'New':
                    barcode = self.env['ir.actions.report'].barcode(
                        'Code128', rec.payment_reference, width=600, height=100, humanreadable=1
                    )
                    rec.barcode_img = base64.b64encode(barcode)
                else:
                    rec.barcode_img = False

    def do_something(self) :
            logger.info('============= inside do_something ============')

    

