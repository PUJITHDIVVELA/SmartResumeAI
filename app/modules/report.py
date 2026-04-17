from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(score, matched, missing):
    doc = SimpleDocTemplate("report.pdf")
    styles = getSampleStyleSheet()

    content = []
    content.append(Paragraph(f"Match Score: {score}%", styles["Normal"]))
    content.append(Paragraph(f"Matched Skills: {', '.join(matched)}", styles["Normal"]))
    content.append(Paragraph(f"Missing Skills: {', '.join(missing)}", styles["Normal"]))

    doc.build(content)
    return "report.pdf"
