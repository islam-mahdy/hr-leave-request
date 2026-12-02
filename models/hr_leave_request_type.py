from odoo import models, fields, api

class HrLeaveRequestType(models.Model):
    _name = 'hr.leave.request.type'
    _description = 'Leave Type'

    name = fields.Char(
        string='Request Type', copy=False, required=True,
    )
    code = fields.Char(
        string='Request Reference', copy=False, required=True,
        readonly=True, default="New"
    )
    requires_allocation = fields.Boolean(default=True)
    active = fields.Boolean(default=True, index=True)




    _request_type_unique = models.Constraint(
        'UNIQUE(name)',
        'This Request Type reference already exists',)

    @api.model_create_multi
    def create(self, vals_list):

        for val in vals_list:
            if not val.get('code') or val.get('code', 'New') == 'New':
                val['code'] = self.env['ir.sequence'].next_by_code(
                    'hr.leave.request.type.seq'
                ) or "New HR Leave Request"

        return super().create(vals_list)