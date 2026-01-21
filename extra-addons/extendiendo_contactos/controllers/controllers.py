# -*- coding: utf-8 -*-
# from odoo import http


# class ExtendiendoContactos(http.Controller):
#     @http.route('/extendiendo_contactos/extendiendo_contactos', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/extendiendo_contactos/extendiendo_contactos/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('extendiendo_contactos.listing', {
#             'root': '/extendiendo_contactos/extendiendo_contactos',
#             'objects': http.request.env['extendiendo_contactos.extendiendo_contactos'].search([]),
#         })

#     @http.route('/extendiendo_contactos/extendiendo_contactos/objects/<model("extendiendo_contactos.extendiendo_contactos"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('extendiendo_contactos.object', {
#             'object': obj
#         })

