# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class hidde-modules(models.Model):
#     _name = 'hidde-modules.hidde-modules'
#     _description = 'hidde-modules.hidde-modules'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

