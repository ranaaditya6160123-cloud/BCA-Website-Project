import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable, Image as RLImage
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            if self._pageNumber > 1: # Suppress page number on cover page
                self.draw_footer(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_footer(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#64748b"))
        # Clean page number at bottom center without header/footer text
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawCentredString(595.2756 / 2.0, 25, page_str)
        self.restoreState()


def build_pdf(filename="Dream_Car_Store_Project_Report.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=40,
        rightMargin=40,
        topMargin=40,
        bottomMargin=45
    )
    
    styles = getSampleStyleSheet()
    
    # Custom Palette
    c_primary = colors.HexColor("#0f172a")
    c_blue = colors.HexColor("#2563eb")
    c_secondary = colors.HexColor("#1e293b")
    c_text = colors.HexColor("#334155")
    c_muted = colors.HexColor("#64748b")
    c_border = colors.HexColor("#cbd5e1")
    c_bg_light = colors.HexColor("#f8fafc")
    
    # Typography Styles
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=c_primary,
        alignment=1
    )
    
    sub_title_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=c_muted,
        alignment=1
    )
    
    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=c_primary,
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )
    
    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=c_blue,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=c_text,
        alignment=4,
        spaceAfter=5
    )

    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=c_text,
        leftIndent=14,
        spaceAfter=3
    )

    tbl_head_style = ParagraphStyle(
        'TblHead',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.white,
        alignment=0
    )

    tbl_cell_style = ParagraphStyle(
        'TblCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=10.5,
        textColor=c_text
    )

    tbl_cell_bold = ParagraphStyle(
        'TblCellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10.5,
        textColor=c_primary
    )

    caption_style = ParagraphStyle(
        'CaptionStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8,
        leading=10,
        textColor=c_muted,
        alignment=1,
        spaceAfter=8
    )

    story = []

    # =========================================================================
    # COVER PAGE
    # =========================================================================
    logo_file = 'extracted_sample_media/image1.jpeg'
    if os.path.exists(logo_file):
        logo_img = RLImage(logo_file, width=70, height=70)
        logo_img.hAlign = 'CENTER'
        story.append(logo_img)
        story.append(Spacer(1, 10))

    story.append(Paragraph("C. B. PATEL COMPUTER COLLEGE, SURAT", title_style))
    story.append(Paragraph("AFFILIATED TO VEER NARMAD SOUTH GUJARAT UNIVERSITY", sub_title_style))
    story.append(Spacer(1, 15))

    story.append(HRFlowable(width="60%", thickness=1.5, color=c_blue, spaceBefore=4, spaceAfter=15))

    proj_title_style = ParagraphStyle(
        'ProjTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=c_blue,
        alignment=1
    )
    story.append(Paragraph("A PROJECT REPORT ON<br/><b>\"DREAM CAR STORE\"</b>", proj_title_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph("(Automobile Showroom & Dealership Management System)", sub_title_style))
    story.append(Spacer(1, 12))

    story.append(Paragraph(
        "SUBMITTED IN PARTIAL FULFILLMENT OF THE REQUIREMENTS<br/>"
        "FOR THE DEGREE OF <b>BACHELOR OF COMPUTER APPLICATIONS [B.C.A] (SEMESTER - 5)</b><br/>"
        "ACADEMIC YEAR: 2026 - 2027",
        sub_title_style
    ))
    story.append(Spacer(1, 35))

    # Guide & Students Table
    personnel_data = [
        [
            Paragraph("<b>GUIDED BY:</b>", ParagraphStyle('PLabel', fontName='Helvetica-Bold', fontSize=10, textColor=c_blue)),
            Paragraph("<b>SUBMITTED BY:</b>", ParagraphStyle('PLabel2', fontName='Helvetica-Bold', fontSize=10, textColor=c_blue))
        ],
        [
            Paragraph("<b>Prof. Mulik Sir</b><br/>Assistant Professor<br/>Dept. of Computer Applications<br/>C. B. Patel Computer College", body_style),
            Paragraph("<b>1) Rana Aditya</b><br/><b>2) Mumbaiwala Madhav</b><br/><b>3) Tanawala Harshil</b><br/>B.C.A. Semester - 5", body_style)
        ]
    ]
    p_table = Table(personnel_data, colWidths=[250, 260])
    p_table.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,0), 1, c_border),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(p_table)

    story.append(PageBreak())

    # =========================================================================
    # PREFACE & ACKNOWLEDGEMENT
    # =========================================================================
    story.append(Paragraph("PREFACE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))
    preface_text = (
        "Before tasking the project work for foundation, it is vital to have an exact understanding of what a \"PROJECT\" encompasses. "
        "The project consists of seven foundational letters, each carrying its own distinct significance:<br/>"
        "&bull; <b>‘P’ for Planning:</b> Careful planning of application architecture, UI schemas, and database collections.<br/>"
        "&bull; <b>‘R’ for Resource:</b> Deploying modern web resources including React, Node.js, Express, and MongoDB.<br/>"
        "&bull; <b>‘O’ for Operation:</b> Designing clean operational procedures for showroom visitors and management.<br/>"
        "&bull; <b>‘J’ for Joint Efforts:</b> Collaborative development, pair-programming, and iterative review.<br/>"
        "&bull; <b>‘E’ for Engineering:</b> Engineering scalable full-stack REST API communication.<br/>"
        "&bull; <b>‘C’ for Communication:</b> Responsive interfaces, feedback toasts, and clear client-admin data flows.<br/>"
        "&bull; <b>‘T’ for Task of Working:</b> Constructing a production-ready, fully functional web platform.<br/><br/>"
        "We are proud to present this project on \"Dream Car Store\" to C. B. Patel Computer College. This application bridges "
        "classroom theory with practical software engineering."
    )
    story.append(Paragraph(preface_text, body_style))
    story.append(Spacer(1, 10))

    story.append(Paragraph("ACKNOWLEDGEMENT", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))
    ack_text = (
        "Accomplishment requires the effort and guidance of many mentors, and this work is no exception. "
        "We express our heartfelt gratitude towards our internal project guide <b>Prof. Mulik Sir</b> for his invaluable suggestions, "
        "continuous direction, and technical guidance throughout the course of this project. His deep knowledge and mentorship "
        "have always been a constant source of inspiration.<br/><br/>"
        "We take special privilege in thanking our respected Principal Sir and all faculty members of C. B. Patel Computer College "
        "for providing excellent computer laboratory infrastructure and necessary software facilities.<br/><br/>"
        "Finally, our deepest gratitude goes to our parents, colleagues, and batchmates for their constant encouragement.<br/><br/>"
        "<b>Submitted by:</b><br/>"
        "1) Rana Aditya<br/>"
        "2) Mumbaiwala Madhav<br/>"
        "3) Tanawala Harshil"
    )
    story.append(Paragraph(ack_text, body_style))
    story.append(Spacer(1, 10))

    story.append(Paragraph("ABSTRACT", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))
    abs_text = (
        "The <b>Dream Car Store</b> is a high-performance web-based Automobile Showroom and Dealership Management Platform. "
        "It provides a digital showroom where customers can explore luxury vehicles with high-resolution imagery, detailed specifications, "
        "and pricing. It includes an interactive 2-column shopping cart with instant quantity steppers and dual payment options "
        "(UPI Instant Verification and Cash on Handover). The administrative portal empowers showroom owners to manage vehicle listings "
        "with image uploads, review customer orders, and audit registered clients with sequential counting."
    )
    story.append(Paragraph(abs_text, body_style))

    story.append(PageBreak())

    # =========================================================================
    # INDEX / TABLE OF CONTENTS (Page 3)
    # =========================================================================
    story.append(Paragraph("INDEX / TABLE OF CONTENTS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=10))

    index_data = [
        [Paragraph("<b>No.</b>", tbl_head_style), Paragraph("<b>Chapter / Topic Title</b>", tbl_head_style), Paragraph("<b>Page No.</b>", tbl_head_style)],
        [Paragraph("1", tbl_cell_bold), Paragraph("Preface & Acknowledgement", tbl_cell_bold), Paragraph("2", tbl_cell_style)],
        [Paragraph("2", tbl_cell_bold), Paragraph("Project Abstract", tbl_cell_bold), Paragraph("2", tbl_cell_style)],
        [Paragraph("3", tbl_cell_bold), Paragraph("Index / Table of Contents", tbl_cell_bold), Paragraph("3", tbl_cell_style)],
        [Paragraph("4", tbl_cell_bold), Paragraph("Project Introduction & Profile (1.2 Project Profile)", tbl_cell_bold), Paragraph("4", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.1 Hardware & Software Requirements", tbl_cell_style), Paragraph("4", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.2 Tools & Technologies Used (React, Node, Express, Mongo)", tbl_cell_style), Paragraph("4", tbl_cell_style)],
        [Paragraph("5", tbl_cell_bold), Paragraph("System Analysis & Data Flow Diagrams", tbl_cell_bold), Paragraph("5", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.1 Context-Level DFD (Level 0)", tbl_cell_style), Paragraph("5", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.2 Functional Modules DFD (Level 1)", tbl_cell_style), Paragraph("5", tbl_cell_style)],
        [Paragraph("6", tbl_cell_bold), Paragraph("UML Diagrams & Database Design", tbl_cell_bold), Paragraph("6", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;6.1 UML Use Case Diagram", tbl_cell_style), Paragraph("6", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;6.2 Data Dictionary & MongoDB Collection Schemas", tbl_cell_style), Paragraph("6", tbl_cell_style)],
        [Paragraph("7", tbl_cell_bold), Paragraph("User Interface Design Report (System Screenshots)", tbl_cell_bold), Paragraph("7 - 9", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;7.1 Customer Portal: Home, Products Catalog & Details", tbl_cell_style), Paragraph("7", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;7.2 Customer Portal: Redesigned 2-Column Cart & Orders", tbl_cell_style), Paragraph("8", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;7.3 Admin Portal: Inventory Management & Orders", tbl_cell_style), Paragraph("9", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;7.4 Admin Portal: Manage Users (Sequential No. 1, 2, 3...)", tbl_cell_style), Paragraph("9", tbl_cell_style)],
        [Paragraph("8", tbl_cell_bold), Paragraph("Core Source Code Implementation (Main Topics)", tbl_cell_bold), Paragraph("10 - 11", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;8.1 Database Schemas & Models (userModel.cjs)", tbl_cell_style), Paragraph("10", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;8.2 Core Backend REST APIs (server.cjs)", tbl_cell_style), Paragraph("10", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;8.3 Redesigned Cart Logic & Stepper (Cart.jsx)", tbl_cell_style), Paragraph("11", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;8.4 Admin Sequential User Auditing (Users.jsx)", tbl_cell_style), Paragraph("11", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;8.5 Admin Inventory Upload Engine (Product.jsx)", tbl_cell_style), Paragraph("11", tbl_cell_style)],
        [Paragraph("9", tbl_cell_bold), Paragraph("Software Testing Report & Validation Matrix", tbl_cell_bold), Paragraph("12", tbl_cell_style)],
        [Paragraph("", tbl_cell_style), Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;9.1 Test Cases (TC-01 to TC-07) Execution Table", tbl_cell_style), Paragraph("12", tbl_cell_style)],
        [Paragraph("10", tbl_cell_bold), Paragraph("Limitations of the System & Future Scope", tbl_cell_bold), Paragraph("12", tbl_cell_style)],
        [Paragraph("11", tbl_cell_bold), Paragraph("References & Bibliography", tbl_cell_bold), Paragraph("12", tbl_cell_style)]
    ]

    t_index = Table(index_data, colWidths=[35, 420, 55])
    t_index.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, c_border),
        ('TOPPADDING', (0,0), (-1,-1), 2.8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.8),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (2,0), (2,-1), 'CENTER'),
    ]))
    story.append(t_index)

    story.append(PageBreak())

    # =========================================================================
    # PROJECT PROFILE & TOOLS
    # =========================================================================
    story.append(Paragraph("1.2 PROJECT PROFILE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))

    prof_table_data = [
        [Paragraph("<b>Project Attribute</b>", tbl_head_style), Paragraph("<b>Specification Details</b>", tbl_head_style)],
        [Paragraph("Project Title", tbl_cell_bold), Paragraph("Dream Car Store (Automobile Showroom & Management System)", tbl_cell_style)],
        [Paragraph("Project Category", tbl_cell_bold), Paragraph("Full-Stack Web Application (Advanced Web Development)", tbl_cell_style)],
        [Paragraph("Front-End", tbl_cell_bold), Paragraph("React 19, Vite, Vanilla CSS, Bootstrap 5", tbl_cell_style)],
        [Paragraph("Back-End", tbl_cell_bold), Paragraph("Node.js, Express.js REST APIs, Multer File Upload Engine", tbl_cell_style)],
        [Paragraph("Database", tbl_cell_bold), Paragraph("MongoDB 8.0 (NoSQL Database Server)", tbl_cell_style)],
        [Paragraph("Project Guide", tbl_cell_bold), Paragraph("Prof. Mulik Sir (Assistant Professor, Dept of BCA)", tbl_cell_style)],
        [Paragraph("Submitted By", tbl_cell_bold), Paragraph("1) Rana Aditya   2) Mumbaiwala Madhav   3) Tanawala Harshil", tbl_cell_style)],
        [Paragraph("Institution", tbl_cell_bold), Paragraph("C. B. Patel Computer College, Surat (Affiliated to VNSGU)", tbl_cell_style)]
    ]
    t_prof = Table(prof_table_data, colWidths=[140, 370])
    t_prof.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('GRID', (0,0), (-1,-1), 0.5, c_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_prof)
    story.append(Spacer(1, 14))

    story.append(Paragraph("HARDWARE & SOFTWARE REQUIREMENTS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))
    hw_data = [
        [Paragraph("<b>Resource</b>", tbl_head_style), Paragraph("<b>Minimum Required</b>", tbl_head_style), Paragraph("<b>Recommended Configuration</b>", tbl_head_style)],
        [Paragraph("Processor", tbl_cell_bold), Paragraph("Intel Core i3 / AMD Dual Core", tbl_cell_style), Paragraph("Intel Core i5 / AMD Ryzen 5 or higher", tbl_cell_style)],
        [Paragraph("RAM", tbl_cell_bold), Paragraph("4 GB RAM", tbl_cell_style), Paragraph("8 GB / 16 GB DDR4 RAM", tbl_cell_style)],
        [Paragraph("Storage", tbl_cell_bold), Paragraph("120 GB HDD", tbl_cell_style), Paragraph("256 GB NVMe SSD or higher", tbl_cell_style)],
        [Paragraph("Operating System", tbl_cell_bold), Paragraph("Windows 10 / Ubuntu 20.04", tbl_cell_style), Paragraph("Windows 11 / macOS / Linux", tbl_cell_style)],
        [Paragraph("Runtime & DB", tbl_cell_bold), Paragraph("Node.js v18+, MongoDB v6.0", tbl_cell_style), Paragraph("Node.js v20+, MongoDB v8.0 Community", tbl_cell_style)]
    ]
    t_hw = Table(hw_data, colWidths=[110, 180, 220])
    t_hw.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_secondary),
        ('GRID', (0,0), (-1,-1), 0.5, c_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_hw)

    story.append(PageBreak())

    # =========================================================================
    # DIAGRAMS: DFD LEVEL 0 & LEVEL 1
    # =========================================================================
    story.append(Paragraph("SYSTEM ANALYSIS & DATA FLOW DIAGRAMS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))

    story.append(Paragraph("Context Level DFD (Level 0)", h2_style))
    if os.path.exists('diagrams/dfd_level0.png'):
        img_dfd0 = RLImage('diagrams/dfd_level0.png', width=500, height=210)
        img_dfd0.hAlign = 'CENTER'
        story.append(img_dfd0)
        story.append(Paragraph("Figure 1: Context-Level (Level 0) Data Flow Diagram for Dream Car Store", caption_style))

    story.append(Spacer(1, 10))
    story.append(Paragraph("Functional Modules DFD (Level 1)", h2_style))
    if os.path.exists('diagrams/dfd_level1.png'):
        img_dfd1 = RLImage('diagrams/dfd_level1.png', width=500, height=250)
        img_dfd1.hAlign = 'CENTER'
        story.append(img_dfd1)
        story.append(Paragraph("Figure 2: Level 1 Data Flow Diagram illustrating subsystem interactions", caption_style))

    story.append(PageBreak())

    # =========================================================================
    # UML DIAGRAM & DATA DICTIONARY
    # =========================================================================
    story.append(Paragraph("UML USE CASE DIAGRAM & DATABASE DESIGN", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))

    if os.path.exists('diagrams/uml_usecase.png'):
        img_uml = RLImage('diagrams/uml_usecase.png', width=480, height=250)
        img_uml.hAlign = 'CENTER'
        story.append(img_uml)
        story.append(Paragraph("Figure 3: UML Use Case Diagram for Customer and Administrator Actors", caption_style))

    story.append(Paragraph("Data Dictionary & Collection Schemas", h2_style))
    schema_data = [
        [Paragraph("<b>Collection</b>", tbl_head_style), Paragraph("<b>Key Fields</b>", tbl_head_style), Paragraph("<b>Data Types</b>", tbl_head_style), Paragraph("<b>Description</b>", tbl_head_style)],
        [Paragraph("products", tbl_cell_bold), Paragraph("_id, pname, description, price, pimg", tbl_cell_style), Paragraph("ObjectId, String, String, Number, String", tbl_cell_style), Paragraph("Showroom inventory catalog with specifications and car photo", tbl_cell_style)],
        [Paragraph("registers (users)", tbl_cell_bold), Paragraph("_id, name, email, password, gender, city, profile", tbl_cell_style), Paragraph("ObjectId, String, String, String, String, String, String", tbl_cell_style), Paragraph("Registered customer credentials and city details", tbl_cell_style)],
        [Paragraph("carts", tbl_cell_bold), Paragraph("_id, pid, uid, quantity", tbl_cell_style), Paragraph("ObjectId, ObjectId, ObjectId, Number", tbl_cell_style), Paragraph("Active customer shopping cart items with quantity steppers", tbl_cell_style)],
        [Paragraph("orders", tbl_cell_bold), Paragraph("_id, pid, uid, payment_method, upi_id, order_date", tbl_cell_style), Paragraph("ObjectId, ObjectId, ObjectId, String, String, Date", tbl_cell_style), Paragraph("Confirmed car bookings with UPI ID or cash handover tracking", tbl_cell_style)]
    ]
    t_sch = Table(schema_data, colWidths=[90, 160, 130, 130])
    t_sch.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('GRID', (0,0), (-1,-1), 0.5, c_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_sch)

    story.append(PageBreak())

    # =========================================================================
    # USER INTERFACE SCREENSHOTS - CUSTOMER PORTAL
    # =========================================================================
    story.append(Paragraph("USER INTERFACE DESIGN: CUSTOMER SHOWROOM PORTAL", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))

    if os.path.exists('screenshots/customer_home.png'):
        img1 = RLImage('screenshots/customer_home.png', width=480, height=220)
        img1.hAlign = 'CENTER'
        story.append(img1)
        story.append(Paragraph("Figure 4: Customer Portal - Home Page with Hero Banner and Featured Fleet", caption_style))

    if os.path.exists('screenshots/customer_products.png'):
        img2 = RLImage('screenshots/customer_products.png', width=480, height=220)
        img2.hAlign = 'CENTER'
        story.append(img2)
        story.append(Paragraph("Figure 5: Customer Portal - Vehicle Catalog with Dynamic Price Slider and Search", caption_style))

    story.append(PageBreak())

    # Customer Product Details & Newly Redesigned Cart
    story.append(Paragraph("USER INTERFACE DESIGN: DETAILS & REDESIGNED CART", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))

    if os.path.exists('screenshots/customer_prod_details.png'):
        img3 = RLImage('screenshots/customer_prod_details.png', width=480, height=215)
        img3.hAlign = 'CENTER'
        story.append(img3)
        story.append(Paragraph("Figure 6: Customer Portal - Vehicle Details with Specifications and Pricing", caption_style))

    if os.path.exists('screenshots/customer_cart.png'):
        img4 = RLImage('screenshots/customer_cart.png', width=480, height=215)
        img4.hAlign = 'CENTER'
        story.append(img4)
        story.append(Paragraph("Figure 7: Customer Portal - Modern 2-Column Cart with Steppers & Instant UPI Verification", caption_style))

    story.append(PageBreak())

    # Customer Orders & Admin Dashboard
    story.append(Paragraph("USER INTERFACE DESIGN: ORDERS & ADMIN PORTAL", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))

    if os.path.exists('screenshots/customer_orders.png'):
        img5 = RLImage('screenshots/customer_orders.png', width=480, height=215)
        img5.hAlign = 'CENTER'
        story.append(img5)
        story.append(Paragraph("Figure 8: Customer Portal - Order History & Live Delivery Status", caption_style))

    if os.path.exists('screenshots/admin_dashboard.png'):
        img6 = RLImage('screenshots/admin_dashboard.png', width=480, height=215)
        img6.hAlign = 'CENTER'
        story.append(img6)
        story.append(Paragraph("Figure 9: Admin Management Portal - Vehicle Catalog & Add Car Form", caption_style))

    story.append(PageBreak())

    # Admin Users (with No. count 1,2,3...) & Admin Orders
    story.append(Paragraph("USER INTERFACE DESIGN: ADMIN USERS & ORDERS MANAGEMENT", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))

    if os.path.exists('screenshots/admin_users.png'):
        img7 = RLImage('screenshots/admin_users.png', width=480, height=215)
        img7.hAlign = 'CENTER'
        story.append(img7)
        story.append(Paragraph("Figure 10: Admin Portal - Manage Users Table with Sequential Index Counting (No. 1, 2, 3...)", caption_style))

    if os.path.exists('screenshots/admin_orders.png'):
        img8 = RLImage('screenshots/admin_orders.png', width=480, height=215)
        img8.hAlign = 'CENTER'
        story.append(img8)
        story.append(Paragraph("Figure 11: Admin Portal - View Customer Orders with Location and Payment Mode", caption_style))

    story.append(PageBreak())

    # =========================================================================
    # CORE SOURCE CODE - MAIN TOPICS
    # =========================================================================
    story.append(Paragraph("CORE SOURCE CODE IMPLEMENTATION (MAIN TOPICS)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))

    code_block_style = ParagraphStyle(
        'CodeBlock',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=6.8,
        leading=9.2,
        textColor=colors.HexColor("#0f172a")
    )

    def add_code_snippet(title, code_str):
        story.append(Paragraph(title, h2_style))
        # Wrap in table box
        code_p = Paragraph(code_str.replace("\n", "<br/>").replace(" ", "&nbsp;"), code_block_style)
        tbl = Table([[code_p]], colWidths=[510])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f8fafc")),
            ('BOX', (0,0), (-1,-1), 0.75, colors.HexColor("#cbd5e1")),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(tbl)
        story.append(Spacer(1, 8))

    # Snippet 1: userModel.cjs
    c1 = """const mongoose = require("mongoose");

// Product Schema (Showroom Car Catalog)
const productSchema = new mongoose.Schema({
  pname: { type: String, required: true },
  pimg: { type: String, required: true },
  description: { type: String, required: true },
  price: { type: Number, required: true }
});

// User / Customer Registration Schema
const register = new mongoose.Schema({
  name: String, email: String, password: String,
  gender: String, city: String, profile: String
});

// Active Shopping Cart & Booking Schema
const cart = new mongoose.Schema({
  order_date: { type: Date, default: Date.now },
  pid: String, uid: String,
  status: { type: String, default: "cart" },
  payment_method: { type: String, default: "UPI" },
  upi_id: { type: String, default: "dreamcar@upi" }
});

const Product = mongoose.model("product", productSchema, "products");
const Register = mongoose.model("register", register, "registers");
const Cart = mongoose.model("cart", cart, "carts");

module.exports = { Product, Register, Cart };"""
    add_code_snippet("7.1 Database Schemas & Models (client/src/userModel.cjs)", c1)

    # Snippet 2: server.cjs
    c2 = """// Aggregation Pipeline for Relational Cart Lookup
const cartLookupPipeline = [
  { $addFields: {
      uidObjectId: { $toObjectId: "$uid" },
      pidObjectId: { $toObjectId: "$pid" }
  }},
  { $lookup: {
      from: "registers", localField: "uidObjectId",
      foreignField: "_id", as: "user_details"
  }},
  { $lookup: {
      from: "products", localField: "pidObjectId",
      foreignField: "_id", as: "product_details"
  }}
];

// Get User Cart with Product and Client Metadata
app.get("/cart/:id", async (req, res) => {
  const { id } = req.params;
  try {
    const cartdata = await Cart.aggregate([
      { $match: { uid: id, $or: [{ status: "cart" }, { status: { $exists: false } }] } },
      ...cartLookupPipeline
    ]);
    res.status(200).send(cartdata);
  } catch (err) { res.status(500).send("Error fetching cart"); }
});

// Place Order API with Dual Payment Processing
app.post("/placeOrder", async (req, res) => {
  const { id, payment_method, upi_id } = req.body;
  try {
    const updateFields = {
      status: "ordered",
      order_date: Date.now(),
      payment_method: payment_method || "UPI",
      upi_id: payment_method === "UPI" ? upi_id : null
    };
    await Cart.updateMany(
      { uid: id, $or: [{ status: "cart" }, { status: { $exists: false } }] },
      { $set: updateFields }
    );
    res.status(200).json({ message: "Order placed successfully" });
  } catch (err) { res.status(500).json({ message: "Error placing order" }); }
});"""
    add_code_snippet("7.2 Core Backend REST APIs (client/src/server.cjs)", c2)

    story.append(PageBreak())

    # Snippet 3: Cart.jsx
    c3 = """// Interactive Quantity Stepper and Total Calculation
const handleQtyChange = (itemId, val) => {
  const num = Math.max(1, parseInt(val, 10) || 1);
  setQuantities((prev) => ({ ...prev, [itemId]: num }));
};

// Dynamic Total Calculation
const total = data.reduce((sum, item) => {
  const product = item.product_details?.[0] || {};
  const qty = quantities[item._id] || 1;
  return sum + Number(product.price || 0) * qty;
}, 0);

// Order Placement Handler with Validation
const handlePlaceOrder = async () => {
  if (data.length === 0) return;
  if (paymentMethod === "UPI" && !upiId.trim()) {
    showToast("Please enter your UPI ID", "error");
    return;
  }
  setPlacing(true);
  try {
    const response = await fetch("http://localhost:4000/placeOrder", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        id: uid,
        payment_method: paymentMethod,
        upi_id: paymentMethod === "UPI" ? upiId.trim() : null
      })
    });
    if (response.ok) {
      showToast("Order placed successfully!", "success");
      setTimeout(() => navigate("/orders"), 1000);
    }
  } catch (err) { console.error(err); }
  finally { setPlacing(false); }
};"""
    add_code_snippet("7.3 Redesigned Cart Logic & Payment Handler (client/src/Pages/Cart.jsx)", c3)

    # Snippet 4: Users.jsx
    c4 = """// Admin Customer Management with Sequential Index Count
<thead>
  <tr>
    <th style={{ width: "60px" }}>No.</th>
    <th>Name</th>
    <th>Email</th>
    <th>Gender</th>
    <th>City</th>
  </tr>
</thead>
<tbody>
  {users.map((user, index) => (
    <tr key={user._id}>
      <td className="fw-bold text-secondary">{index + 1}</td>
      <td className="fw-semibold">{user.name}</td>
      <td>{user.email}</td>
      <td className="text-capitalize">{user.gender || "-"}</td>
      <td>{user.city || "-"}</td>
    </tr>
  ))}
</tbody>"""
    add_code_snippet("7.4 Admin Sequential User Auditing (admin/src/Pages/Users.jsx)", c4)

    # Snippet 5: Admin Product Multer Upload
    c5 = """// Admin Add New Car with Multipart Image Upload (admin/src/Pages/Product.jsx)
const handleSubmit = async (e) => {
  e.preventDefault();
  const data = new FormData();
  data.append("pname", formData.pname);
  data.append("description", formData.description);
  data.append("price", formData.price);
  data.append("pimg", formData.pimg); // Uploaded via Multer

  const response = await fetch("http://localhost:5000/products", {
    method: "POST",
    body: data
  });
  if (response.ok) {
    alert("Vehicle added to showroom catalog successfully!");
    fetchProducts();
  }
};"""
    add_code_snippet("7.5 Admin Inventory Upload Engine (admin/src/Pages/Product.jsx)", c5)

    story.append(PageBreak())

    # =========================================================================
    # SOFTWARE TESTING REPORT & TEST CASES
    # =========================================================================
    story.append(Paragraph("SOFTWARE TESTING REPORT & VALIDATION MATRIX", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))

    story.append(Paragraph(
        "Software testing is an essential verification activity ensuring that the software product meets defined business "
        "and architectural requirements. Both black-box and integration testing methodologies were applied across client "
        "and administrative workflows.", body_style
    ))
    story.append(Spacer(1, 6))

    tc_data = [
        [Paragraph("<b>TC #</b>", tbl_head_style), Paragraph("<b>Test Scope</b>", tbl_head_style), Paragraph("<b>Input Condition</b>", tbl_head_style), Paragraph("<b>Expected Behavior</b>", tbl_head_style), Paragraph("<b>Result</b>", tbl_head_style)],
        [Paragraph("TC-01", tbl_cell_bold), Paragraph("User Login", tbl_cell_style), Paragraph("Valid registered email and password", tbl_cell_style), Paragraph("Store session in localStorage; route to Home", tbl_cell_style), Paragraph("<b>PASSED</b>", ParagraphStyle('PPass', fontName='Helvetica-Bold', fontSize=8, textColor=colors.HexColor("#16a34a")))],
        [Paragraph("TC-02", tbl_cell_bold), Paragraph("Car Image Upload", tbl_cell_style), Paragraph("Upload valid PNG/JPEG via Multer", tbl_cell_style), Paragraph("Save image to /uploads; render in car list", tbl_cell_style), Paragraph("<b>PASSED</b>", ParagraphStyle('PPass', fontName='Helvetica-Bold', fontSize=8, textColor=colors.HexColor("#16a34a")))],
        [Paragraph("TC-03", tbl_cell_bold), Paragraph("Cart Quantity Stepper", tbl_cell_style), Paragraph("Click '+' on cart item", tbl_cell_style), Paragraph("Quantity updates from 1 to 2; recalculates total", tbl_cell_style), Paragraph("<b>PASSED</b>", ParagraphStyle('PPass', fontName='Helvetica-Bold', fontSize=8, textColor=colors.HexColor("#16a34a")))],
        [Paragraph("TC-04", tbl_cell_bold), Paragraph("UPI ID Validation", tbl_cell_style), Paragraph("Select UPI mode with empty text field", tbl_cell_style), Paragraph("Show error toast 'Please enter your UPI ID'", tbl_cell_style), Paragraph("<b>PASSED</b>", ParagraphStyle('PPass', fontName='Helvetica-Bold', fontSize=8, textColor=colors.HexColor("#16a34a")))],
        [Paragraph("TC-05", tbl_cell_bold), Paragraph("Order Submission", tbl_cell_style), Paragraph("Click 'Confirm & Place Order'", tbl_cell_style), Paragraph("POST /placeOrder; redirect to /orders", tbl_cell_style), Paragraph("<b>PASSED</b>", ParagraphStyle('PPass', fontName='Helvetica-Bold', fontSize=8, textColor=colors.HexColor("#16a34a")))],
        [Paragraph("TC-06", tbl_cell_bold), Paragraph("Sequential Users Table", tbl_cell_style), Paragraph("Admin opens /users page", tbl_cell_style), Paragraph("Render customers with 'No.' index 1, 2, 3...", tbl_cell_style), Paragraph("<b>PASSED</b>", ParagraphStyle('PPass', fontName='Helvetica-Bold', fontSize=8, textColor=colors.HexColor("#16a34a")))],
        [Paragraph("TC-07", tbl_cell_bold), Paragraph("Admin Sidebar Email", tbl_cell_style), Paragraph("Render Admin layout sidebar", tbl_cell_style), Paragraph("Display updated email 'admin123@gmail.com'", tbl_cell_style), Paragraph("<b>PASSED</b>", ParagraphStyle('PPass', fontName='Helvetica-Bold', fontSize=8, textColor=colors.HexColor("#16a34a")))]
    ]
    t_tc = Table(tc_data, colWidths=[40, 100, 140, 165, 65])
    t_tc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('GRID', (0,0), (-1,-1), 0.5, c_border),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
    ]))
    story.append(t_tc)
    story.append(Spacer(1, 14))

    # =========================================================================
    # LIMITATIONS, FUTURE ENHANCEMENTS & REFERENCES
    # =========================================================================
    story.append(Paragraph("LIMITATIONS & FUTURE SCOPE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))
    lim_future = (
        "<b>System Limitations:</b><br/>"
        "&bull; Primary currency support is currently configured for Indian Rupees (INR).<br/>"
        "&bull; Payment validation operates via client UPI verification rather than direct banking webhook callbacks.<br/><br/>"
        "<b>Future Enhancements:</b><br/>"
        "&bull; Integration with live payment gateways like Razorpay, Stripe, or Paytm.<br/>"
        "&bull; 360-degree interactive 3D WebGL car exterior and interior configurator.<br/>"
        "&bull; AI-driven car recommendation bot based on customer budget and preference.<br/>"
        "&bull; Cross-platform mobile application developed using React Native."
    )
    story.append(Paragraph(lim_future, body_style))
    story.append(Spacer(1, 10))

    story.append(Paragraph("REFERENCES & BIBLIOGRAPHY", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_border, spaceBefore=4, spaceAfter=8))
    refs_text = (
        "1. <b>React Official Documentation:</b> https://react.dev/ - Component lifecycle, Hooks, and Virtual DOM.<br/>"
        "2. <b>Express.js Framework Guide:</b> https://expressjs.com/ - Middleware routing and REST architecture.<br/>"
        "3. <b>MongoDB Manual:</b> https://www.mongodb.com/docs/ - Schema modeling and aggregation pipelines.<br/>"
        "4. <b>Bootstrap Documentation:</b> https://getbootstrap.com/ - Responsive layout grids and components.<br/>"
        "5. <b>Roger S. Pressman:</b> <i>Software Engineering: A Practitioner's Approach</i>, 8th Edition, McGraw-Hill.<br/>"
        "6. <b>David Flanagan:</b> <i>JavaScript: The Definitive Guide</i>, 7th Edition, O'Reilly Media."
    )
    story.append(Paragraph(refs_text, body_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF built successfully: {filename}")

if __name__ == "__main__":
    build_pdf()
