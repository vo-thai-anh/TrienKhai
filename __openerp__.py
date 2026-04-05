# -*- coding: utf-8 -*-
{
    'name': 'Nha Sach',
    'version': '1.0',
    'summary': 'Quản lý nhà sách với sách và loại sách',
    'description': 'Module Nha Sach quản lý sách và loại sách, bao gồm 4 chức năng trạng thái sách.',
    'author': ' Võ Thái Anh 2 , Trần Bình',
    'category': 'Sales',
    'depends': ['base'],
    'data': [
        'views/book_views.xml',
        'views/category_views.xml',
        'views/menu.xml',
        'security/ir.model.access.csv'
    ],
    'installable': True,
    'application': False,
}
