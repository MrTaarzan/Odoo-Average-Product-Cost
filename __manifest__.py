{
	'name': 'Product Average Cost',
	'version': '20.0.1.0.0',
	'depends': ['base','purchase'],
	'summary': 'Used for calculating Average Price of product',
	'author': 'Taarzan',
	'category': 'Purchase',
	'license': 'LGPL-3',
	'sequence': 7,
	'installable':True,
	'description': 'Used for calculating Average Price of product from past purchases',
	'data': [
		'security/ir.access.csv',
		'views/product_product_views.xml',
	],
}