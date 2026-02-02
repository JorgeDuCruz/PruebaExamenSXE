# -*- coding: utf-8 -*-

from odoo import models, fields, api


class examen_sxe(models.Model):
    _name = 'examen_sxe.examen_sxe'
    _description = 'examen_sxe.examen_sxe'

    name = fields.Char(string = "Nombre",required=True)
    last_name = fields.Char(string = "Apellidos",required=True)
    project = fields.Text(string = "Proyecto")
    tutor = fields.Selection([
        ("diego_alonso","Diego Alonso"),
        ("manuel_guimarei","Manuel Guimarei"),
        ("manuel_araujo","Manuel Araujo"),
        ("damian_nogueiras","Damian Nogueiras"),
        ("sin_tutor","Sin tutor")
    ],
    default="sin_tutor",
    string = "Tutor del proyecto")
    horas_dia = fields.Integer(string = "Horas al dia",required = True)
    horas_mes = fields.Integer(string= "Horas al mes",compute= "_horas_mes")
#
    @api.depends('horas_dia')
    def _horas_mes(self):
        for record in self:
            dia = record.horas_dia
            if dia < 0 or dia > 24:
                record.horas_dia = 1
                dia = 1
            record.horas_mes = dia*30

