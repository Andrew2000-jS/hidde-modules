# -*- coding: utf-8 -*-
# from odoo import http


# class Hidde-modules(http.Controller):
#     @http.route('/hidde-modules/hidde-modules', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/hidde-modules/hidde-modules/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('hidde-modules.listing', {
#             'root': '/hidde-modules/hidde-modules',
#             'objects': http.request.env['hidde-modules.hidde-modules'].search([]),
#         })

#     @http.route('/hidde-modules/hidde-modules/objects/<model("hidde-modules.hidde-modules"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('hidde-modules.object', {
#             'object': obj
#         })

