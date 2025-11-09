from odoo import models, fields, api

class SaleChecklist(models.Model):
    _name = 'sale.checklist'
    _description = 'Sale Checklist'

    name = fields.Char(required=True)
    code = fields.Char(required=True)

    _sql_constraints = [
        ('code_unique', 'unique(code)', 'The code must be unique.')
    ]


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    checklist_ids = fields.Many2many(
        'sale.checklist',
        string='Checklist',
        help='Tasks to be verified for this sale order'
    )

    def action_create_demo_checklist(self):
        # Button action to creates a new sale order via customer_create_demo.
        new_order = self.customer_create_demo()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Demo Sale Order',
            'res_model': 'sale.order',
            'view_mode': 'form',
            'res_id': new_order.id,
            'target': 'current',
        }

    def customer_create_demo(self):

        checklist_model = self.env['sale.checklist']

        # Create 2 new unique checklist items if they don't exist
        c1 = checklist_model.search([('code', '=', 'check_inventory')], limit=1)
        if not c1:
            c1 = checklist_model.create({'name': 'Check Inventory', 'code': 'check_inventory'})

        c2 = checklist_model.search([('code', '=', 'verify_quantity')], limit=1)
        if not c2:
            c2 = checklist_model.create({'name': 'Verify Quantity', 'code': 'verify_quantity'})

        # Get predefined checklists
        predefined_checklists = checklist_model.search([
            ('code', 'in', ['verify_customer', 'verify_pricelist', 'contact_customer'])
        ])

        # Select 2 unique + 2 predefined (leave one unmarked)
        selected_predefined = predefined_checklists[:2]
        selected_tasks = c1 | c2 | selected_predefined

        # Create a new sale order
        new_order = self.create({
            'partner_id': self.env.ref('base.res_partner_1').id,
            'checklist_ids': [(6, 0, selected_tasks.ids)],
        })

        # Return the created sale order
        return new_order
