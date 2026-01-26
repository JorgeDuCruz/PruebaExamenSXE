# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class tarea21_p(models.Model):
#     _name = 'tarea21_p.tarea21_p'
#     _description = 'tarea21_p.tarea21_p'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

