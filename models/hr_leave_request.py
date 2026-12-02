from odoo import fields, models, api, _
from odoo.exceptions import ValidationError


MANAGER_GROUP = 'hr_leave_request.group_hr_leave_manager'
class HrLeaveRequest(models.Model):
    _name = 'hr.leave.request'
    _description = 'HR Leave Request'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'start_date desc'

    name = fields.Char(
        string='Request Reference', copy=False, required=True,
        readonly=True, default="New"
    )

    leave_type_id = fields.Many2one(
        'hr.leave.request.type', string='Leave Type', required=True, index=True,
        tracking=True,
    )

    employee_id = fields.Many2one(
        'hr.employee', string='Employee', copy=False, required=True,
        default=lambda self: self.env.user.employee_id, tracking=True, index=True,
    )
    department_id = fields.Many2one(
        related='employee_id.department_id', store=True, string='Department',
    )
    manager_id = fields.Many2one(
        'hr.employee', string='Manager', copy=False, required=True,
        related='employee_id.parent_id',
    )
    start_date = fields.Datetime(required=True, tracking=True,)
    end_date = fields.Datetime(required=True, tracking=True,)
    number_of_days = fields.Float(
        compute='_compute_number_of_days', store=True
    )

    reason = fields.Text(string='Reason', copy=False, required=True, tracking=True,)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('refused', 'Refused'),
        ('cancelled', 'Cancelled'),
    ], required=True, default='draft', copy=False, index=True, tracking=True,)

    notes  = fields.Text(string='Notes', copy=False)

    def _check_is_manager(self):
        return self.env.user.has_group(MANAGER_GROUP)

    @api.constrains('start_date', 'end_date')
    def _check_request_date(self):
        for request in self:
            if request.start_date and request.start_date < fields.Datetime.now():
                if not request._check_is_manager():
                    raise ValidationError(_(
                        "You cannot request a leave in the past.\n"
                        "Only manager can do this."
                    ))

            if request.end_date and request.start_date and request.end_date < request.start_date:
                raise ValidationError(_(
                    "Start date cannot be after the end date."
                ))

    @api.constrains('employee_id', 'start_date', 'end_date', 'state')
    def _check_overlap(self):
        for rec in self:
            if rec.state in ('cancelled', 'refused'):
                continue
            domain = [
                ('employee_id', '=', rec.employee_id.id),
                ('id', '!=', rec.id),
                ('state', 'not in', ('cancelled', 'refused')),
                ('start_date', '<=', rec.end_date),
                ('end_date', '>=', rec.start_date),
            ]
            if self.search_count(domain):
                raise ValidationError(_('You already have a leave request overlapping these dates.'))

    @api.depends('start_date', 'end_date')
    def _compute_number_of_days(self):
        for request in self:
            if request.start_date and request.end_date:
                delta = (request.end_date - request.start_date).days + 1
                request.number_of_days = max(delta, 0)
            else:
                request.number_of_days = 0


    @api.model_create_multi
    def create(self, vals_list):

        for val in vals_list:
            if not val.get('name') or val.get('name', 'New') == 'New':
                val['name'] = self.env['ir.sequence'].next_by_code(
                    'hr.leave.request.seq'
                ) or "New HR Leave Request"

        return super().create(vals_list)


    def _check_state_transition(self, new_state):
        allowed_states = {
            'submitted': ['draft'],
            'approved': ['submitted'],
            'refused': ['submitted'],
            'cancelled': ['draft'],
        }
        for request in self:
            if request.state not in allowed_states[new_state]:
                raise ValidationError(_(
                    f"The request should be {allowed_states[new_state][0]} before {new_state}. "
                ))


    def action_submit(self):
        self._check_state_transition('submitted')
        self.write({'state': 'submitted'})

    def action_approve(self):
        self._check_state_transition('approved')
        if not self._check_is_manager():
            raise ValidationError(_(
                "Only HR Leave manager can Approve this Request."
            ))
        self.write({'state': 'approved'})

    def action_refuse(self):
        self._check_state_transition('refused')
        if not self._check_is_manager():
            raise ValidationError(_(
                "Only HR Leave manager can efuse this request."
            ))
        self.write({'state': 'refused'})

    def action_cancel(self):
        self._check_state_transition('cancelled')
        self.write({'state': 'cancelled'})





















