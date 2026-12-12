import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8.5)
        self.setFillColor(colors.HexColor("#666666"))

        # Footer: page numbers only
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(558, 36, page_text)

        self.setStrokeColor(colors.HexColor("#CBD5E0"))
        self.setLineWidth(0.75)
        self.line(54, 48, 558, 48)

        self.restoreState()

def generate_pdf(filename):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=54, leftMargin=54,
        topMargin=54, bottomMargin=54
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#0F294A"),
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#008080"),
        spaceAfter=8
    )

    h2_style = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=colors.HexColor("#0F294A"),
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#2D3748"),
        spaceAfter=4
    )

    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.white
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#2D3748")
    )

    story = []

    # Title & Subtitle
    story.append(Paragraph("Registration Screen with Intents and Passing Data - Lab Submission", title_style))
    story.append(Paragraph("INF253 Applications Development and Emerging Technologies (CTAPDEVL)", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#008080"), spaceAfter=6))

    # Section 1: Test Log (Step 8 Table)
    story.append(Paragraph("1. Test Log (Step 8 Results Table)", h2_style))

    test_data = [
        [Paragraph("Case", table_header), Paragraph("Expected Result", table_header), Paragraph("Actual Result", table_header), Paragraph("Status", table_header)],

        [Paragraph("<b>1. Valid name & email</b>", table_cell),
         Paragraph("Details screen shows 'Registered: ' with name and email.", table_cell),
         Paragraph("Successfully displayed 'Registered: John Dave Ramirez' and 'johndaveramirez467@gmail.com'.", table_cell),
         Paragraph("<font color='#008080'><b>PASS</b></font>", table_cell)],

        [Paragraph("<b>2. Blank name/email</b>", table_cell),
         Paragraph("Stays on form with validation prompt.", table_cell),
         Paragraph("Form blocked navigation and correctly showed prompt: 'Enter your full name first.'", table_cell),
         Paragraph("<font color='#008080'><b>PASS</b></font>", table_cell)],

        [Paragraph("<b>3. Missing extra</b>", table_cell),
         Paragraph("Details screen shows 'Name not provided' and 'Email not provided'.", table_cell),
         Paragraph("Gracefully rendered fallback text: 'Registered: Name not provided' and 'Email not provided'.", table_cell),
         Paragraph("<font color='#008080'><b>PASS</b></font>", table_cell)],

        [Paragraph("<b>4. Rotation</b>", table_cell),
         Paragraph("Shown name and email survive rotation.", table_cell),
         Paragraph("Rotated emulator; name and email successfully survived configuration change.", table_cell),
         Paragraph("<font color='#008080'><b>PASS</b></font>", table_cell)],

        [Paragraph("<b>5. Share</b>", table_cell),
         Paragraph("Tap Share. Chooser appears with name only.", table_cell),
         Paragraph("Share chooser dialog appeared correctly with text 'Registered: John Dave Ramirez'.", table_cell),
         Paragraph("<font color='#008080'><b>PASS</b></font>", table_cell)],
    ]

    test_table = Table(test_data, colWidths=[80, 155, 189, 80])
    test_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0F294A")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(test_table)
    story.append(Spacer(1, 6))

    # Section 2: Screenshots Gallery
    story.append(Paragraph("2. Labeled Screenshots Gallery", h2_style))
    story.append(Paragraph("The following verified screenshots demonstrate application execution across test scenarios:", body_style))
    story.append(Spacer(1, 2))

    scratch_dir = "/home/adrian/StudioProjects/EventRegistration_INF253/.artifacts/c402d92d-55d2-4d79-b4ce-cfaec7c9d5a7/scratch"

    img_reg = os.path.join(scratch_dir, "screenshot_registration.png")
    img_det = os.path.join(scratch_dir, "screenshot_details.png")
    img_fb = os.path.join(scratch_dir, "screenshot_fallback.png")
    img_sh = os.path.join(scratch_dir, "screenshot_share.png")

    def make_img(path, caption):
        if os.path.exists(path):
            im = Image(path, width=135, height=270)
            im.hAlign = 'CENTER'
            return [im, Spacer(1, 2), Paragraph(f"<b>{caption}</b>", ParagraphStyle('Cap', parent=body_style, alignment=1, fontSize=8, textColor=colors.HexColor("#008080"))), Spacer(1, 4)]
        else:
            return [Paragraph(f"<i>[Missing: {caption}]</i>", body_style)]

    col1 = make_img(img_reg, "Fig 1: Registration Form")
    col2 = make_img(img_det, "Fig 2: Details Screen")
    col3 = make_img(img_fb, "Fig 3: Fallback Screen")
    col4 = make_img(img_sh, "Fig 4: Share Chooser")

    screenshot_table_data = [
        [col1, col2],
        [col3, col4]
    ]

    sc_table = Table(screenshot_table_data, colWidths=[252, 252])
    sc_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))

    story.append(sc_table)
    story.append(Spacer(1, 4))

    # Section 3: Reflection
    story.append(Paragraph("3. Reflection", h2_style))
    reflection_text = (
        "<b>1. Explicit Intent for Details Screen:</b> The details screen uses an explicit Intent because it explicitly targets "
        "<code>RegistrationDetailsActivity.class</code> within our own application package, ensuring secure and direct data transmission between internal activities.<br/><br/>"
        "<b>2. Implicit Intent for Sharing:</b> The share feature uses an implicit Intent (<code>Intent.ACTION_SEND</code>) because it delegates the action "
        "to any external application registered on the device capable of handling plain text data, without requiring prior knowledge of the receiving app.<br/><br/>"
        "<b>3. Blank Fields vs. Missing Data:</b> A blank field indicates that the user left input empty during local form validation, which prevents navigation "
        "and prompts the user. In contrast, missing data (such as omitted Intent extras) represents an absence of transferred payload across activity boundaries, "
        "which is safely caught and handled using robust fallback values to prevent app crashes."
    )

    refl_table = Table([[Paragraph(reflection_text, body_style)]], colWidths=[504])
    refl_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F4F7F9")),
        ('BOX', (0,0), (-1,-1), 1.2, colors.HexColor("#008080")),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(refl_table)

    doc.build(story, canvasmaker=NumberedCanvas)
    print("PDF generated successfully:", filename)

if __name__ == '__main__':
    generate_pdf("/home/adrian/StudioProjects/EventRegistration_INF253/INF253_Lab_Submission_John_Dave_Ramirez.pdf")
    os.makedirs("/home/adrian/.cache/Google/AndroidStudio2026.2.2/projects/eventregistration_inf253.3c2498d3/.artifacts/a7cff124-21a4-478c-baae-08a48b09eae3/scratch/", exist_ok=True)
    generate_pdf("/home/adrian/.cache/Google/AndroidStudio2026.2.2/projects/eventregistration_inf253.3c2498d3/.artifacts/a7cff124-21a4-478c-baae-08a48b09eae3/scratch/INF253_Lab_Submission_John_Dave_Ramirez.pdf")
