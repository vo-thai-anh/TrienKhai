# -*- coding: utf-8 -*-
from openerp.osv import osv, fields

class book_category(osv.osv):
    _name = 'book.category'
    _description = 'Book Category'

    def _compute_book_count(self, cr, uid, ids, field_name, arg, context=None):
        res = {}
        for category in self.browse(cr, uid, ids, context=context):
            res[category.id] = len(category.book_ids)
        return res

    _columns = {
        'name': fields.char('Category Name', size=128, required=True),
        'description': fields.text('Description'),
        'book_ids': fields.one2many('book.book', 'category_id', 'Books'),
        'book_count': fields.function(_compute_book_count, type='integer', string='Number of Books'),
    }

    _defaults = {
    }
