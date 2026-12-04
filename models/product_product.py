from odoo import models,fields,api


class ProductProduct(models.Model):
	_inherit = 'product.product'
	
	avg_cost = fields.Float(string='Average Cost', compute='_compute_avg_cost', default='standard_price')
	order_line_ids = fields.One2many('purchase.order.line', 'product_id', string='Purchase Orders')
	total_price = fields.Char('Total Price')
	total_quantity = fields.Char('Total Quantity')
	
	@api.depends('order_line_ids','total_quantity','total_price')
	def _compute_avg_cost(self):
		for record in self:
			if record.order_line_ids.product_id == self:
				record.total_price = sum(record.order_line_ids.mapped('price_unit'))
				record.total_quantity = sum(record.order_line_ids.mapped('product_qty'))
			
			record.avg_cost = float(record.total_price)/float(record.total_quantity)
			print(record.avg_cost)
