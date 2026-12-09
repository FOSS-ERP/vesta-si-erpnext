import frappe
from frappe import _

def validate_secondary_row_inspection(self):
    if not self.inspection_required:
        return

    for row in self.items:
        if row.get("secondary_item_type") and not row.quality_inspection:
            msg = _("Row #{0}: Quality Inspection is required for Item {1}").format(
                row.idx, frappe.bold(row.item_code)
            )
            if self.docstatus == 1:
                frappe.throw(msg, title=_("Inspection Required"))
            else:
                frappe.msgprint(msg, title=_("Inspection Required"), indicator="blue")

def validate_manufactured_row_material(self, method):
    validate_secondary_row_inspection(self)
    error_data = []
    missing_data = []
    if self.stock_entry_type in ["Manufacture",'Repack']:
        for row in self.items:
            is_output = row.is_finished_item or row.get("secondary_item_type") or row.get("is_scrap_item")

            if not is_output and not row.s_warehouse:
                error_data.append(row)

            if not row.s_warehouse and not is_output:
                frappe.throw(f"Row #{row.idx}:- Please enable <b style='color:red;'>Is Finished Item</b> or set a <b style='color:red;'>Type</b> (Scrap / By-Product / Co-Product) when source warehouse left blank")

    if error_data:
        message  = '<b>Note: Please specify the source warehouse for the raw materials listed below.</b> <br><br>'
        for row in error_data:
            message += f"<p>Row #{row.idx}:- Raw material <span style='color:red; font-weight: bold;'>{row.item_code} {row.qty} quantity</span> has been manufactured in <span style='color:red; font-weight: bold;'>{row.t_warehouse} </span> warehouse.</p><br>"

        if message:
            frappe.throw(
                msg= message,
                title=_("Warning"),
            )
# on validate event
# "vesta_si_erpnext.vesta_si_erpnext.doc_events.stock_entry.validate_manufactured_row_material"