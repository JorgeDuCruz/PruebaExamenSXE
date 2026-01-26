# -*- coding: utf-8 -*-
from odoo import http
class DirectorioController(http.Controller):
   @http.route('/directorio/empresas', auth='public', website=True)
   def index(self, **kw):
       # 1. Buscamos en el modelo estándar de Contactos (res.partner)
       # Filtramos para ver solo empresas (is_company=True)
       empresas = http.request.env['res.partner'].sudo().search([
           ('is_company', '=', True)
       ], limit=10) # Limitamos a 10 para el ejemplo
       # 2. Pasamos los datos a la plantilla
       return http.request.render('tarea21_p.web_empresas', {
           'lista_empresas': empresas
       })


