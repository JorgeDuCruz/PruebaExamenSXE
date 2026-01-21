# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class extendiendo_contactos(models.Model):
#     _name = 'extendiendo_contactos.extendiendo_contactos'
#     _description = 'extendiendo_contactos.extendiendo_contactos'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

