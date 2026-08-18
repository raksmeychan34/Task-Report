import io
import base64

from odoo import models, fields


class EfilingPurchasesWizard(models.TransientModel):
    _name = "efiling.purchases.wizard"
    _description = "E-Filing Purchases Report Wizard"

    state = fields.Selection(
        [("choose", "Choose Dates"), ("get", "Download")], default="choose")
    date_from = fields.Date(
        required=True,
        default=lambda self: fields.Date.context_today(self).replace(day=1))
    date_to = fields.Date(required=True, default=fields.Date.context_today)
    file_data = fields.Binary(string="E-Filing Purchases.xlsx", readonly=True)
    file_name = fields.Char(readonly=True)

    def action_generate(self):
        self.ensure_one()
        xlsx_data = self._build_xlsx()
        self.write({
            "state": "get",
            "file_data": base64.b64encode(xlsx_data),
            "file_name": "efiling_purchases_%s_%s.xlsx" % (self.date_from, self.date_to),
        })
        return {"type": "ir.actions.act_window", "res_model": "efiling.purchases.wizard",
                "view_mode": "form", "res_id": self.id, "target": "new"}

    def action_back(self):
        self.ensure_one()
        self.write({"state": "choose"})
        return {"type": "ir.actions.act_window", "res_model": "efiling.purchases.wizard",
                "view_mode": "form", "res_id": self.id, "target": "new"}

    def _build_xlsx(self):
        import xlsxwriter
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {"in_memory": True})

        title_fmt = workbook.add_format({"bg_color": "#F2F2F2", "align": "right", "valign": "vcenter"})
        header_fmt = workbook.add_format({
            "bg_color": "#4472C4", "font_color": "#000000", "text_wrap": True,
            "align": "center", "valign": "vcenter", "border": 1,
        })
        cell_fmt = workbook.add_format({"border": 1})
        date_fmt = workbook.add_format({"border": 1, "num_format": "dd-mm-yyyy"})

        self._write_purchase_sheet(workbook, title_fmt, header_fmt, cell_fmt, date_fmt)

        workbook.close()
        output.seek(0)
        return output.read()

    def _write_purchase_sheet(self, workbook, title_fmt, header_fmt, cell_fmt, date_fmt):
        sheet = workbook.add_worksheet("PURCHASE")

        widths = {"A": 7.71, "B": 16.29, "C": 28, "D": 10.86, "E": 14.71,
                   "F": 21.43, "G": 21.14, "H": 16.86, "I": 21.43, "K": 60.29}
        for col, w in widths.items():
            sheet.set_column(f"{col}:{col}", w)

        sheet.merge_range("A1:B1", "លេខសម្គាល់អត្តសញ្ញាណ៖", title_fmt)
        sheet.write(0, 3, "សម្រាប់ខែ៖", title_fmt)

        # row 2 (merged 2-row headers)
        sheet.merge_range("A2:A3", "ល.រ*", header_fmt)
        sheet.merge_range("B2:B3", "កាលបរិច្ឆេទ*", header_fmt)
        sheet.merge_range("C2:C3", "លេខវិក្កយបត្រ ឬ ប្រតិវេទន៍គយ*", header_fmt)
        sheet.merge_range("D2:G2", "អ្នកផ្គត់ផ្គង់", header_fmt)
        sheet.merge_range("H2:H3", "ប្រភេទផ្គត់ផ្គង់ទំនិញ ឬសេវាកម្ម", header_fmt)
        sheet.merge_range("I2:I3", "តម្លៃសរុបជាប់* អតប", header_fmt)
        sheet.merge_range("J2:J3", "តម្លៃសរុបមិនជាប់ អតប", header_fmt)
        sheet.merge_range("K2:K3", "បរិយាយ*", header_fmt)

        # row 3 (supplier sub-columns)
        sheet.write("D3", "ប្រភេទ*", header_fmt)
        sheet.write("E3", "លេខសម្គាល់*", header_fmt)
        sheet.write("F3", "ឈ្មោះ(ខ្មែរ)", header_fmt)
        sheet.write("G3", "ឈ្មោះ(ឡាតាំង)", header_fmt)

        moves = self.env["account.move"].search([
            ("move_type", "=", "in_invoice"),
            ("state", "=", "posted"),
            ("invoice_date", ">=", self.date_from),
            ("invoice_date", "<=", self.date_to),
        ], order="invoice_date, name")

        row = 3
        seq = 1
        for move in moves:
            for line in move.invoice_line_ids.filtered(lambda l: not l.display_type):
                sheet.write(row, 0, seq, cell_fmt)
                sheet.write_datetime(row, 1, move.invoice_date, date_fmt)
                sheet.write(row, 2, move.name, cell_fmt)
                sheet.write(row, 3, 3, cell_fmt)
                sheet.write(row, 4, move.partner_id.vat or "", cell_fmt)
                sheet.write(row, 5, move.partner_id.name or "", cell_fmt)
                sheet.write(row, 6, move.partner_id.name or "", cell_fmt)
                sheet.write(row, 7, 3, cell_fmt)
                sheet.write(row, 8, line.price_total, cell_fmt)
                sheet.write(row, 9, 0, cell_fmt)
                sheet.write(row, 10, line.name or "", cell_fmt)
                row += 1
                seq += 1

    def _build_xlsx(self):
        import xlsxwriter
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {"in_memory": True})

        title_fmt = workbook.add_format({"bg_color": "#F2F2F2", "align": "right", "valign": "vcenter"})
        header_fmt = workbook.add_format({
            "bg_color": "#4472C4", "font_color": "#000000", "text_wrap": True,
            "align": "center", "valign": "vcenter", "border": 1,
        })
        cell_fmt = workbook.add_format({"border": 1})
        date_fmt = workbook.add_format({"border": 1, "num_format": "dd-mm-yyyy"})

        self._write_purchase_sheet(workbook, title_fmt, header_fmt, cell_fmt, date_fmt)
        self._write_nontaxable_sheet(workbook, header_fmt, cell_fmt)
        self._write_overseacompany_sheet(workbook, header_fmt, cell_fmt)
        self._write_noted_sheet(workbook, header_fmt, cell_fmt)

        workbook.close()
        output.seek(0)
        return output.read()

    def _write_nontaxable_sheet(self, workbook, header_fmt, cell_fmt):
        sheet = workbook.add_worksheet("NONTAXABLE")
        widths = {"A": 9.18, "B": 25.73, "C": 30.73}
        for col, w in widths.items():
            sheet.set_column(f"{col}:{col}", w)
        headers = ["ល.រ*", "លេខសម្គាល់អត្តសញ្ញាណ*", "ឈ្មោះ(ខ្មែរ)*",
                "ឈ្មោះ(ឡាតាំង)*", "លេខទូរស័ព្ទ"]
        for col, text in enumerate(headers):
            sheet.write(0, col, text, header_fmt)

    def _write_overseacompany_sheet(self, workbook, header_fmt, cell_fmt):
        sheet = workbook.add_worksheet("OVERSEACOMPANY")
        widths = {"A": 9.18, "B": 30.73, "E": 25.73, "H": 40.73}
        for col, w in widths.items():
            sheet.set_column(f"{col}:{col}", w)
        headers = ["ល.រ*", "លេខអត្ដសញ្ញាណកម្មបរទេស*", "ឈ្មោះសហគ្រាស (ខ្មែរ)",
                "ឈ្មោះសហគ្រាស (ឡាតាំង)*", "លេខកូដប្រទេស*",
                "លេខទូរស័ព្ទសហគ្រាស*", "សារអេឡិកត្រូនិក*", "អាសយដ្ឋាន*"]
        for col, text in enumerate(headers):
            sheet.write(0, col, text, header_fmt)

    def _write_noted_sheet(self, workbook, header_fmt, cell_fmt):
        sheet = workbook.add_worksheet("NOTED")
       