from odoo import Command, fields, models
from odoo.exceptions import UserError


class StockRequest(models.Model):
    _name = "retail.stock.request"
    _description = "Permintaan Stok Toko"
    _rec_name = "product_id"

    source_warehouse_id = fields.Many2one("stock.warehouse", string="Gudang Asal")
    warehouse_id = fields.Many2one("stock.warehouse", string="Toko", required=True)
    product_id = fields.Many2one("product.product", string="Produk", required=True)
    qty = fields.Float(string="Jumlah", default=1.0)
    picking_id = fields.Many2one("stock.picking", string="Transfer", readonly=True, copy=False)
    state = fields.Selection(
        [("draft", "Draft"), ("submitted", "Diajukan"), ("approved", "Disetujui")],
        default="draft", readonly=True,
    )

    _check_qty = models.Constraint("CHECK(qty > 0)", "Jumlah harus lebih dari 0.")

    def action_submit(self):
        self.filtered(lambda r: r.state == "draft").state = "submitted"

    def action_approve(self):
        if not self.env.user.has_group("retail_stock_request.group_store_manager"):
            raise UserError("Hanya manajer gudang yang boleh menyetujui.")
        for rec in self.filtered(lambda r: r.state == "submitted"):
            src = rec.source_warehouse_id
            if not src:
                raise UserError("Isi Gudang Asal dulu.")
            if src == rec.warehouse_id:
                raise UserError("Gudang asal dan toko tidak boleh sama.")
            picking = self.env["stock.picking"].create({
                "picking_type_id": src.int_type_id.id,
                "location_id": src.lot_stock_id.id,
                "location_dest_id": rec.warehouse_id.lot_stock_id.id,
                "origin": f"Permintaan Stok #{rec.id}",
                "move_ids": [Command.create({
                    "product_id": rec.product_id.id,
                    "product_uom_qty": rec.qty,
                    "location_id": src.lot_stock_id.id,
                    "location_dest_id": rec.warehouse_id.lot_stock_id.id,
                })],
            })
            picking.action_confirm()
            rec.write({"state": "approved", "picking_id": picking.id})
