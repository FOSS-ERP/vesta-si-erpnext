frappe.ui.form.on("Journal Entry", {
    refresh(frm) {
        if (frm.doc.reversal_of && frm.doc.docstatus === 0) {
            frm.toggle_enable(["cheque_no", "cheque_date"], true);
        }
    }
});