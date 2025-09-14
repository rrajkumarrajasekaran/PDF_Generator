from fpdf import FPDF
import pandas as pd

pdf = FPDF(orientation='P', unit="mm", format="A4")

df = pd.read_csv("topics.csv")

for index,rows in df.iterrows():
    pdf.add_page()
    pdf.set_font(family="Times", style="B", size=12)
    pdf.set_text_color(100,100,100)
    pdf.cell(0, 12, rows['Topic'], 0, 1, "L")
    pdf.line(10,19,200,19)


# pdf.set_font(family="Times", style="B", size=12)
# pdf.cell(0,12,"Hello There",1,1,"L")
# pdf.cell(0,12,"Hi There",1,1,"L")

pdf.output("output.pdf")