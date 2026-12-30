"""The monitor must not implement an alternate password-to-API-token flow."""
import frappe
from frappe import _


@frappe.whitelist(allow_guest=True)
def login(**kwargs):
    """Retired endpoint: use Frappe's standard login and security policies."""
    frappe.throw(
        _("This legacy monitor login is disabled. Use the standard Frappe login."),
        frappe.AuthenticationError,
    )
