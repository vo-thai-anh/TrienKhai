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
        'color': fields.integer('Color Index'),
}
    _defaults = {
        'state': 'available',
        'quantity': 1,
    }

    # Các hàm xử lý nút bấm (Sửa trạng thái nhanh)
    def action_mark_available(self, cr, uid, ids, context=None):
        return self.write(cr, uid, ids, {'state': 'available'}, context=context)
    
    def action_mark_lost(self, cr, uid, ids, context=None):
        return self.write(cr, uid, ids, {'state': 'lost'}, context=context)

    def action_delete(self, cr, uid, ids, context=None):
        self.unlink(cr, uid, ids, context=context)
        return {'type': 'ir.actions.act_window_close'}