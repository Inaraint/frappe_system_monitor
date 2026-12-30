"""Authenticated, bounded-cost system statistics for the monitor page."""
import datetime
import platform

import frappe
import psutil


def _snapshot():
    frappe.only_for("System Manager")
    result = frappe._dict()
    result.platform = platform.system()
    result.running_since = datetime.datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S")
    result.desctable = frappe.render_template(
        "frappe_system_monitor/frappe_system_monitor/page/system_monitor/desctable.html",
        context=dict(name=result.platform, release=platform.release(), running_since=result.running_since),
    )
    try:
        frequencies = psutil.cpu_freq(percpu=True) or []
    except (NotImplementedError, AttributeError, OSError):
        frequencies = []
    values = [value.current for value in frequencies] or [0]
    result.cpu = frappe._dict(
        percent=psutil.cpu_percent(interval=None),
        cpu_max=max([value.max or value.current for value in frequencies] or [1]),
        cpu_freq_list=[["CPU"] + [str(i + 1) for i in range(len(values))], [""] + values],
    )
    result.memory = frappe._dict(percent=psutil.virtual_memory().percent)
    result.disk = frappe._dict(percent=psutil.disk_usage("/").percent)
    return result


@frappe.whitelist()
def execute(**kwargs):
    return _snapshot()


@frappe.whitelist()
def server_status(**kwargs):
    return _snapshot()
