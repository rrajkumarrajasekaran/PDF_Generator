from fpdf import FPDF
import pandas as pd

pdf = FPDF(orientation='P', unit="mm", format="A4")
pdf.set_auto_page_break(auto=False, margin=0)

df = pd.read_csv("topics.csv")

for index,rows in df.iterrows():
    # Creates a page with Title
    pdf.add_page()
    # Sets its parameters
    pdf.set_font(family="Times", style="B", size=24)
    pdf.set_text_color(100,100,100)
    # Write the header
    pdf.cell(0, 12, rows['Topic'], 0, 1, "L")
    # Creates a line
    pdf.line(10,20,200,20)

    # Create a footer
    pdf.ln(265)
    pdf.set_font(family="Times", style="I", size=8)
    pdf.set_text_color(180,180,180)
    pdf.cell(0, 10, rows['Topic'], 0, 1, "R")

    for i in range(rows['Pages'] - 1):
        pdf.add_page()
        pdf.ln(275)
        # Create a footer
        pdf.set_font(family="Times", style="I", size=8)
        pdf.set_text_color(180, 180, 180)
        pdf.cell(0, 10, rows['Topic'], 0, 1, "R")


# pdf.set_font(family="Times", style="B", size=12)
# pdf.cell(0,12,"Hello There",1,1,"L")
# pdf.cell(0,12,"Hi There",1,1,"L")

pdf.output("output.pdf")