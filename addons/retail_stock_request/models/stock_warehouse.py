from odoo import fields, models


class StockWarehouse(models.Model):
    _inherit = "stock.warehouse"

    retail_user_ids = fields.Many2many("res.users", string="Kepala Toko")
