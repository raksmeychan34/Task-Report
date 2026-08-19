import io
import base64

from odoo import models, fields

from . import noted_data
from . import nationalities_data


class WithholdingTaxWizard(models.TransientModel):
    _name = "withholding.tax.wizard"
    _description = "Withholding Tax Report Wizard"

    state = fields.Selection(
        [("choose", "Choose Dates"), ("get", "Download")], default="choose")
    date_from = fields.Date(
        required=True,
        default=lambda self: fields.Date.context_today(self).replace(day=1))
    date_to = fields.Date(required=True, default=fields.Date.context_today)
    file_data = fields.Binary(string="Withholding Tax.xlsx", readonly=True)
    file_name = fields.Char(readonly=True)

    def action_generate(self):
        self.ensure_one()
        xlsx_data = self._build_xlsx()
        self.write({
            "state": "get",
            "file_data": base64.b64encode(xlsx_data),
            "file_name": "withholding_tax_%s_%s.xlsx" % (self.date_from, self.date_to),
        })
        return {"type": "ir.actions.act_window", "res_model": "withholding.tax.wizard",
                "view_mode": "form", "res_id": self.id, "target": "new"}

    def action_back(self):
        self.ensure_one()
        self.write({"state": "choose"})
        return {"type": "ir.actions.act_window", "res_model": "withholding.tax.wizard",
                "view_mode": "form", "res_id": self.id, "target": "new"}

    FONT_NAME = "Khmer OS Siemreap"
    ORANGE_HEADER = "#F4B183"    # WITHHOLDING (Accent 2, Lighter 40%)
    BLUE_HEADER = "#8FAADC"      # INDIVIDUAL / OVERSEACOMPANY (Accent 1, Lighter 40%)
    LIGHTBLUE_HEADER = "#9DC3E6"  # NATIONALITIES (Accent 5, Lighter 40%)
    TITLE_FILL = "#F2F2F2"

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
        orange_header = workbook.add_format({
            **base_font, "font_size": 11, "bg_color": self.ORANGE_HEADER,
            "text_wrap": True, "align": "center", "valign": "vcenter",
            "border": 1, "bottom": 6,
        })
        blue_header = workbook.add_format({
            **base_font, "font_size": 11, "bg_color": self.BLUE_HEADER,
            "text_wrap": True, "align": "center", "valign": "vcenter",
            "border": 1, "bottom": 6,
        })
        lightblue_header = workbook.add_format({
            **base_font, "font_size": 10, "bold": True, "bg_color": self.LIGHTBLUE_HEADER,
            "align": "center", "valign": "vcenter",
        })
        cell_fmt = workbook.add_format({**base_font, "font_size": 10, "align": "center", "valign": "vcenter"})
        text_cell_fmt = workbook.add_format({**base_font, "font_size": 10, "align": "left", "valign": "vcenter"})
        num_fmt = workbook.add_format({
            **base_font, "font_size": 10, "align": "right", "valign": "vcenter", "num_format": "#,##0",
        })
        date_fmt = workbook.add_format({
            **base_font, "font_size": 10, "align": "center", "valign": "vcenter", "num_format": "dd-mm-yyyy",
        })
        list_cell_fmt = workbook.add_format({**base_font, "font_size": 10, "border": 1})

        self._write_withholding_sheet(workbook, title_fmt, title_value_fmt, orange_header, cell_fmt, text_cell_fmt, num_fmt, date_fmt)
        self._write_individual_sheet(workbook, blue_header, cell_fmt)
        self._write_overseacompany_sheet(workbook, blue_header, cell_fmt)
        self._write_nationalities_sheet(workbook, lightblue_header, list_cell_fmt)
        noted_data.write_noted_sheet(workbook, blue_header, cell_fmt, kind="withholding")

        workbook.close()
        output.seek(0)
        return output.read()

    def _write_withholding_sheet(self, workbook, title_fmt, title_value_fmt, header_fmt, cell_fmt, text_cell_fmt, num_fmt, date_fmt):
        sheet = workbook.add_worksheet("WITHHOLDING")

        widths = {"A": 9.14, "B": 15.29, "C": 20.43, "D": 16.43, "E": 11.43,
                  "F": 18, "G": 23.14, "H": 21.43, "I": 21.43}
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

        sheet.merge_range("A2:A3", "ល.រ*", header_fmt)
        sheet.merge_range("B2:B3", "កាលបរិច្ឆេទ*", header_fmt)
        sheet.merge_range("C2:C3", "លេខវិក្កយបត្រ*", header_fmt)
        sheet.merge_range("D2:D3", "ប្រភេទពន្ធកាត់ទុក*", header_fmt)
        sheet.merge_range("E2:G2", "អ្នកទទួលប្រាក់", header_fmt)
        sheet.merge_range("H2:H3", "ប្រភេទប្រតិបត្តិការ*", header_fmt)
        sheet.merge_range("I2:I3", "ទឹកប្រាក់ត្រូវបើក*", header_fmt)
        sheet.write("E3", "ប្រភេទ*", header_fmt)
        sheet.write("F3", "លេខសម្គាល់*", header_fmt)
        sheet.write("G3", "ឈ្មោះ(ខ្មែរ)", header_fmt)

        moves = self.env["account.move"].search([
            ("move_type", "=", "in_invoice"),
            ("state", "=", "posted"),
            ("invoice_date", ">=", self.date_from),
            ("invoice_date", "<=", self.date_to),
        ], order="invoice_date, name")

        row = 3
        seq = 1
        for move in moves:
            wht_lines = move.invoice_line_ids.filtered(
                lambda l: not l.display_type
                and any("withhold" in (t.name or "").lower() for t in l.tax_ids)
            )
            for line in wht_lines:
                wht_tax = line.tax_ids.filtered(lambda t: "withhold" in (t.name or "").lower())[:1]
                sheet.set_row(row, 21.75)
                sheet.write(row, 0, seq, cell_fmt)
                sheet.write_datetime(row, 1, move.invoice_date, date_fmt)
                sheet.write(row, 2, move.name, cell_fmt)
                sheet.write(row, 3, wht_tax.name or "", text_cell_fmt)
                sheet.write(row, 4, 1, cell_fmt)          # recipient type — adjust per NOTED codes
                sheet.write(row, 5, move.partner_id.vat or "", cell_fmt)
                sheet.write(row, 6, move.partner_id.name or "", text_cell_fmt)
                sheet.write(row, 7, 1, cell_fmt)          # transaction type — adjust per NOTED codes
                sheet.write(row, 8, line.price_total, num_fmt)
                row += 1
                seq += 1

    # INDIVIDUAL / OVERSEACOMPANY 
    def _write_individual_sheet(self, workbook, header_fmt, cell_fmt):
        sheet = workbook.add_worksheet("INDIVIDUAL")
        widths = {"A": 9.14, "B": 25.71, "C": 20, "D": 20, "E": 20, "F": 9.14,
                  "G": 15.71, "H": 11.71, "I": 15, "J": 25.57, "K": 22.57,
                  "L": 20.14, "M": 20.0, "N": 9.14}
        for col, w in widths.items():
            sheet.set_column(f"{col}:{col}", w)
        sheet.set_row(0, 24.95)

        headers = ["ល.រ*", "នាមត្រកូល(ខ្មែរ)*", "នាមខ្លួន(ខ្មែរ)*",
                   "នាមត្រកូល(ឡាតាំង)*", "នាមខ្លួន(ឡាតាំង)*", "ភេទ*",
                   "ថ្ងៃខែឆ្នាំកំណើត*", "ជនជាតិ*", "សញ្ជាតិ*",
                   "លេខអត្តសញ្ញាណប័ណ្ណ*", "លិខិតឆ្លងដែន", "លេខទូរស័ព្ទ",
                   "សារអេឡិកត្រូនិក"]
        for col, text in enumerate(headers):
            sheet.write(0, col, text, header_fmt)

    def _write_overseacompany_sheet(self, workbook, header_fmt, cell_fmt):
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

    def _write_nationalities_sheet(self, workbook, header_fmt, cell_fmt):
        sheet = workbook.add_worksheet("NATIONALITIES")
        sheet.set_column("A:A", 20.71)
        sheet.set_row(0, 21)
        sheet.write(0, 0, "តារាងរាយសញ្ជាតិ", header_fmt)
        for i, nat in enumerate(nationalities_data.NATIONALITIES):
            sheet.set_row(1 + i, 21)
            sheet.write(1 + i, 0, nat, cell_fmt)