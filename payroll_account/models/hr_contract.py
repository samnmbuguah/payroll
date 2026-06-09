# Part of Odoo. See LICENSE file for full copyright and licensing details.


from odoo import fields, models


class HrContract(models.Model):
    # Ported to 19.0: the contract concept is carried by hr.version, matching
    # the base `payroll` module which also inherits hr.version.
    _inherit = "hr.version"
    _description = "Employee Contract"

    analytic_account_id = fields.Many2one(
        "account.analytic.account", "Analytic Account"
    )
    journal_id = fields.Many2one("account.journal", "Salary Journal")
