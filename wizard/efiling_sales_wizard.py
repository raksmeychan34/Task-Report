import io
import base64

from odoo import models, fields

from . import noted_data


class EfilingSalesWizard(models.TransientModel):
    _name = "efiling.sales.wizard"
    _description = "E-Filing Sales Report Wizard"

    state = fields.Selection(
        [("choose", "Choose Dates"), ("get", "Download")],
        default="choose",
    )
    date_from = fields.Date(
        string="Date From",
        required=True,
        default=lambda self: fields.Date.context_today(self).replace(day=1),
    )
    date_to = fields.Date(
        string="Date To",
        required=True,
        default=fields.Date.context_today,
    )
    file_data = fields.Binary(string="E-Filing Sales.xlsx", readonly=True)
    file_name = fields.Char(string="File Name", readonly=True)

    def action_generate(self):
        self.ensure_one()
        xlsx_data = self._build_xlsx()
        self.write({
            "state": "get",
            "file_data": base64.b64encode(xlsx_data),
            "file_name": "efiling_sales_%s_%s.xlsx" % (self.date_from, self.date_to),
        })
        return {
            "type": "ir.actions.act_window",
            "res_model": "efiling.sales.wizard",
            "view_mode": "form",
            "res_id": self.id,
            "target": "new",
        }

    def action_back(self):
        self.ensure_one()
        self.write({"state": "choose"})
        return {
            "type": "ir.actions.act_window",
            "res_model": "efiling.sales.wizard",
            "view_mode": "form",
            "res_id": self.id,
            "target": "new",
        }

    # Workbook / formats
   
    FONT_NAME = "Khmer OS Siemreap"
    GREEN_HEADER = "#70AD47"       # SALE header (Accent 6)
    LIGHTBLUE_HEADER = "#8FAADC"   # NONTAXABLE / OVERSEACOMPANY header (Accent 1, Lighter 40%)
    TITLE_FILL = "#F2F2F2"         # top title bar (Background 1, Darker 5%)

    def _build_xlsx(self):
        import xlsxwriter
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {"in_memory": True})

        base_font = {"font_name": self.FONT_NAME}

        title_fmt = workbook.add_format({
            **base_font, "font_size": 11, "bg_color": self.TITLE_FILL,
            "align": "right", "valign": "vcenter",
        })
        title_value_fmt = workbook.add_format({
            **base_font, "font_size": 11, "bold": True, "bg_color": self.TITLE_FILL,
            "align": "left", "valign": "vcenter",
        })
        header_fmt = workbook.add_format({
            **base_font, "font_size": 11, "bg_color": self.GREEN_HEADER,
            "text_wrap": True, "align": "center", "valign": "vcenter", "border": 1,
        })
        subheader_fmt = workbook.add_format({
            **base_font, "font_size": 11, "bg_color": self.LIGHTBLUE_HEADER,
            "text_wrap": True, "align": "center", "valign": "vcenter",
            "border": 1, "bottom": 6,
        })
        cell_fmt = workbook.add_format({**base_font, "font_size": 10, "align": "center", "valign": "vcenter"})
        text_cell_fmt = workbook.add_format({**base_font, "font_size": 10, "align": "left", "valign": "vcenter"})
        num_fmt = workbook.add_format({
            **base_font, "font_size": 10, "align": "right", "valign": "vcenter", "num_format": "#,##0",
        })
        date_fmt = workbook.add_format({
            **base_font, "font_size": 10, "align": "center", "valign": "vcenter", "num_format": "dd-mm-yyyy",
        })

        self._write_sale_sheet(workbook, title_fmt, title_value_fmt, header_fmt, cell_fmt, text_cell_fmt, num_fmt, date_fmt)
        self._write_nontaxable_sheet(workbook, subheader_fmt, cell_fmt, text_cell_fmt)
        self._write_overseacompany_sheet(workbook, subheader_fmt, cell_fmt, text_cell_fmt)
        noted_data.write_noted_sheet(workbook, subheader_fmt, cell_fmt, kind="sales")

        workbook.close()
        output.seek(0)
        return output.read()

    # ------------------------------------------------------------------
    # SALE
    # ------------------------------------------------------------------
    def _write_sale_sheet(self, workbook, title_fmt, title_value_fmt, header_fmt, cell_fmt, text_cell_fmt, num_fmt, date_fmt):
        sheet = workbook.add_worksheet("SALE")

        widths = {
            "A": 7.71, "B": 18.82, "C": 28, "D": 10.82, "E": 14.73, "F": 24.27,
            "G": 23.18, "H": 24.54, "I": 24.54, "J": 8.43, "K": 8.43, "L": 24.54,
            "M": 8.43, "N": 8.43, "O": 8.43, "P": 24.18, "Q": 27.18, "R": 52.82,
        }
        for col, w in widths.items():
            sheet.set_column(f"{col}:{col}", w)

        sheet.set_row(0, 30)
        sheet.set_row(1, 23.25)
        sheet.set_row(2, 24)

        sheet.merge_range("A1:B1", "លេខសម្គាល់អត្តសញ្ញាណ៖", title_fmt)
        company = self.env.company
        sheet.write(0, 2, company.vat or "", title_value_fmt)
        sheet.write(0, 3, "សម្រាប់ខែ៖", title_fmt)
        sheet.write(0, 4, self.date_to.strftime("%m/%Y"), title_value_fmt)

        sheet.merge_range(1, 0, 2, 0, "ល.រ*", header_fmt)
        sheet.merge_range(1, 1, 2, 1, "កាលបរិច្ឆេទ*", header_fmt)
        sheet.merge_range(1, 2, 2, 2, "លេខវិក្កយបត្រ ឬ ប្រតិវេទន៍គយ*", header_fmt)
        sheet.merge_range(1, 3, 1, 6, "អ្នកទិញ", header_fmt)
        sheet.merge_range(1, 7, 2, 7, "ប្រភេទផ្គត់ផ្គង់ទំនិញ*\n ឬសេវាកម្ម", header_fmt)
        sheet.merge_range(1, 8, 2, 8, "តម្លៃសរុបជាប់ អតប*", header_fmt)
        sheet.merge_range(1, 9, 2, 9, "តម្លៃសរុបមិនជាប់ អតប\nឬ អតប អត្រា ០%", header_fmt)
        sheet.merge_range(1, 10, 2, 10, "អាករពិសេសលើ\nទំនិញមួយចំនួន", header_fmt)
        sheet.merge_range(1, 11, 2, 11, "អាករពិសេសលើ\nសេវាមួយចំនួន", header_fmt)
        sheet.merge_range(1, 12, 2, 12, "អាករបំភ្លឺសាធារណៈ", header_fmt)
        sheet.merge_range(1, 13, 2, 13, "អាករលើការស្នាក់នៅ", header_fmt)
        sheet.merge_range(1, 14, 2, 14, "អត្រាប្រាក់រំដោះពន្ធលើប្រាក់ចំណូល*", header_fmt)
        sheet.merge_range(1, 15, 2, 15, "វិស័យ", header_fmt)
        sheet.merge_range(1, 16, 2, 16, "លេខឥណទានរតនាគារជាតិ", header_fmt)
        sheet.merge_range(1, 17, 2, 17, "បរិយាយ*", header_fmt)

        sheet.write(2, 3, "ប្រភេទ*", header_fmt)
        sheet.write(2, 4, "លេខសម្គាល់*", header_fmt)
        sheet.write(2, 5, "ឈ្មោះ(ខ្មែរ)", header_fmt)
        sheet.write(2, 6, "ឈ្មោះ(ឡាតាំង)", header_fmt)

        moves = self.env["account.move"].search([
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
            ("invoice_date", ">=", self.date_from),
            ("invoice_date", "<=", self.date_to),
        ], order="invoice_date, name")

        row = 3
        seq = 1
        for move in moves:
            for line in move.invoice_line_ids.filtered(lambda l: not l.display_type):
                sheet.set_row(row, 21.75)
                sheet.write(row, 0, seq, cell_fmt)
                sheet.write_datetime(row, 1, move.invoice_date, date_fmt)
                sheet.write(row, 2, move.name, cell_fmt)
                sheet.write(row, 3, 3, cell_fmt)
                sheet.write(row, 4, move.partner_id.vat or "", cell_fmt)
                sheet.write(row, 5, move.partner_id.name or "", text_cell_fmt)
                sheet.write(row, 6, move.partner_id.name or "", text_cell_fmt)
                sheet.write(row, 7, 3, cell_fmt)
                sheet.write(row, 8, line.price_total, num_fmt)
                sheet.write(row, 9, 0, num_fmt)
                sheet.write(row, 10, 0, num_fmt)
                sheet.write(row, 11, 0, num_fmt)
                sheet.write(row, 12, 0, num_fmt)
                sheet.write(row, 13, 0, num_fmt)
                sheet.write(row, 14, "1", cell_fmt)
                sheet.write(row, 15, "0", cell_fmt)
                sheet.write(row, 16, "", cell_fmt)
                sheet.write(row, 17, line.name or "", text_cell_fmt)
                row += 1
                seq += 1

    def _write_nontaxable_sheet(self, workbook, header_fmt, cell_fmt, text_cell_fmt):
        sheet = workbook.add_worksheet("NONTAXABLE")
        widths = {"A": 9.14, "B": 25.71, "C": 30.71, "D": 30.71, "E": 18}
        for col, w in widths.items():
            sheet.set_column(f"{col}:{col}", w)
        sheet.set_row(0, 27)
        headers = ["ល.រ*", "លេខសម្គាល់អត្តសញ្ញាណ*", "ឈ្មោះ(ខ្មែរ)*",
                   "ឈ្មោះ(ឡាតាំង)*", "លេខទូរស័ព្ទ"]
        for col, text in enumerate(headers):
            sheet.write(0, col, text, header_fmt)

    def _write_overseacompany_sheet(self, workbook, header_fmt, cell_fmt, text_cell_fmt):
        sheet = workbook.add_worksheet("OVERSEACOMPANY")
        widths = {"A": 9.14, "B": 30.71, "C": 25.71, "D": 25.71, "E": 25.71,
                   "F": 25.71, "G": 25.71, "H": 40.71}
        for col, w in widths.items():
            sheet.set_column(f"{col}:{col}", w)
        sheet.set_row(0, 24)
        headers = ["ល.រ*", "លេខអត្ដសញ្ញាណកម្មបរទេស*", "ឈ្មោះសហគ្រាស (ខ្មែរ)",
                   "ឈ្មោះសហគ្រាស (ឡាតាំង)*", "លេខកូដប្រទេស*",
                   "លេខទូរស័ព្ទសហគ្រាស*", "សារអេឡិកត្រូនិក*", "អាសយដ្ឋាន*"]
        for col, text in enumerate(headers):
            sheet.write(0, col, text, header_fmt)