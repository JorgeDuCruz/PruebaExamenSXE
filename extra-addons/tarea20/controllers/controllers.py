# -*- coding: utf-8 -*-
# from odoo import http


# class Tarea20(http.Controller):
#     @http.route('/tarea20/tarea20', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tarea20/tarea20/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tarea20.listing', {
#             'root': '/tarea20/tarea20',
#             'objects': http.request.env['tarea20.tarea20'].search([]),
#         })

#     @http.route('/tarea20/tarea20/objects/<model("tarea20.tarea20"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tarea20.object', {
#             'object': obj
#         })

