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
    for height in range(20,300,20):
        pdf.line(10,height,200,height)
    # Insert dummy lines before footer
    pdf.ln(265)
    # Write footer
    pdf.set_font(family="Times", style="I", size=8)
    pdf.set_text_color(180,180,180)
    pdf.cell(0, 10, rows['Topic'], 0, 1, "R")

    for i in range(rows['Pages'] - 1):
        # Add empty pages as count mentioned on CSV
        pdf.add_page()
        for height in range(20, 300, 20):
            pdf.line(10, height, 200, height)
        # Insert dummy lines before footer
        pdf.ln(275)
        # Create a footer
        pdf.set_font(family="Times", style="I", size=8)
        pdf.set_text_color(160, 160, 160)
        pdf.cell(0, 10, rows['Topic'], 0, 1, "R")


# pdf.set_font(family="Times", style="B", size=12)
# pdf.cell(0,12,"Hello There",1,1,"L")
# pdf.cell(0,12,"Hi There",1,1,"L")

pdf.output("output.pdf")