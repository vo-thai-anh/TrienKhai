# -*- coding: utf-8 -*-
from openerp.osv import osv, fields
class book_book(osv.osv):
    _name = 'book.book'
    _description = 'Book'
    _columns = {
        'name': fields.char('Title', size=256, required=True),
        'author': fields.char('Author', size=128),
        'isbn': fields.char('ISBN', size=64),
        'category_id': fields.many2one('book.category', 'Category'),
        'publication_date': fields.date('Publication Date'),
        'price': fields.float('Price'),
        'quantity': fields.integer('Quantity'),
        'state': fields.selection([
            ('available', 'Available'),
            ('checked_out', 'Checked Out'),
            ('lost', 'Lost'),
            ('damaged', 'Damaged')
        ], 'Status'),
        'summary': fields.text('Summary'),
    }

    # Các giá trị mặc định được khai báo trong _defaults
    _defaults = {
        'state': 'available',
        'quantity': 1,
    }

    # Hàm xử lý nút bấm (Action) trong bản 7.0 cần có các tham số cr, uid, ids
    def action_mark_available(self, cr, uid, ids, context=None):
        return self.write(cr, uid, ids, {'state': 'available'}, context=context)

    def action_mark_checked_out(self, cr, uid, ids, context=None):
        return self.write(cr, uid, ids, {'state': 'checked_out'}, context=context)

    def action_mark_lost(self, cr, uid, ids, context=None):
        return self.write(cr, uid, ids, {'state': 'lost'}, context=context)

    def action_mark_damaged(self, cr, uid, ids, context=None):
        return self.write(cr, uid, ids, {'state': 'damaged'}, context=context)