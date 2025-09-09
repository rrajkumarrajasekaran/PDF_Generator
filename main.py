from fpdf import FPDF

pdf = FPDF(orientation='P', unit="mm", format="A4")

pdf.add_page()

pdf.set_font(family="Times", style="B", size=12)
pdf.cell(0,12,"Hello There",1,1,"L")
pdf.cell(0,12,"Hi There",1,1,"L")
pdf.output("output.pdf")