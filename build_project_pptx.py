import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_pptx():
    prs = Presentation()
    # 16:9 widescreen format
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]

    # Colors
    c_dark = RGBColor(15, 23, 42)       # #0f172a
    c_blue = RGBColor(37, 99, 235)      # #2563eb
    c_slate = RGBColor(71, 85, 105)     # #475569
    c_light = RGBColor(248, 250, 252)   # #f8fafc
    c_white = RGBColor(255, 255, 255)
    c_border = RGBColor(226, 232, 240)

    logo_path = 'extracted_sample_media/image1.jpeg'

    def add_header(slide, title_text, category_text="DREAM CAR STORE - PROJECT DOCUMENTATION"):
        # Header banner
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.9))
        tf = header_box.text_frame
        tf.word_wrap = True
        p_cat = tf.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = c_blue

        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = c_dark

        # Top right logo if exists
        if os.path.exists(logo_path):
            slide.shapes.add_picture(logo_path, Inches(11.8), Inches(0.35), height=Inches(0.85))

        # Thin divider line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = c_border
        line.line.color.rgb = c_border

    # ==================== SLIDE 1: COVER PAGE ====================
    s1 = prs.slides.add_slide(blank_layout)
    # Background card
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(0.5), Inches(12.133), Inches(6.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = c_light
    bg.line.color.rgb = c_border
    bg.line.width = Pt(1.5)

    if os.path.exists(logo_path):
        s1.shapes.add_picture(logo_path, Inches(5.9), Inches(0.7), height=Inches(1.2))

    t_box = s1.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.333), Inches(4.8))
    tf = t_box.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "C. B. PATEL COMPUTER COLLEGE, SURAT"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = c_dark

    p = tf.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    p.text = "AFFILIATED TO VEER NARMAD SOUTH GUJARAT UNIVERSITY"
    p.font.size = Pt(12)
    p.font.color.rgb = c_slate

    p = tf.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    p.text = "\nA PROJECT REPORT ON\n\"DREAM CAR STORE\""
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = c_blue

    p = tf.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    p.text = "(Automobile Showroom & Management System)\n"
    p.font.size = Pt(14)
    p.font.color.rgb = c_slate

    p = tf.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    p.text = "PARTIAL REQUIREMENT FOR DEGREE OF BACHELOR OF COMPUTER APPLICATIONS [B.C.A] (SEMESTER - 5)"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = c_dark

    p = tf.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    p.text = "ACADEMIC YEAR: 2026 - 2027\n"
    p.font.size = Pt(11)
    p.font.color.rgb = c_slate

    # Left & Right details
    # Left: Guided By
    g_box = s1.shapes.add_textbox(Inches(1.5), Inches(5.2), Inches(4.5), Inches(1.5))
    gtf = g_box.text_frame
    gtf.word_wrap = True
    gp1 = gtf.paragraphs[0]
    gp1.text = "PROJECT GUIDE:"
    gp1.font.bold = True
    gp1.font.size = Pt(13)
    gp1.font.color.rgb = c_blue

    gp2 = gtf.add_paragraph()
    gp2.text = "Prof. Mulik Sir\nAssistant Professor, Dept of BCA"
    gp2.font.size = Pt(13)
    gp2.font.bold = True
    gp2.font.color.rgb = c_dark

    # Right: Submitted By
    sb_box = s1.shapes.add_textbox(Inches(7.2), Inches(5.2), Inches(4.5), Inches(1.5))
    sbtf = sb_box.text_frame
    sbtf.word_wrap = True
    sp1 = sbtf.paragraphs[0]
    sp1.text = "SUBMITTED BY (B.C.A. SEM - 5):"
    sp1.font.bold = True
    sp1.font.size = Pt(13)
    sp1.font.color.rgb = c_blue

    students = ["1) Rana Aditya", "2) Mumbaiwala Madhav", "3) Tanawala Harshil"]
    for s in students:
        sp = sbtf.add_paragraph()
        sp.text = s
        sp.font.size = Pt(12)
        sp.font.bold = True
        sp.font.color.rgb = c_dark

    # ==================== SLIDE 2: PREFACE ====================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Preface")
    p_box = s2.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.733), Inches(5.2))
    ptf = p_box.text_frame
    ptf.word_wrap = True
    p = ptf.paragraphs[0]
    p.text = "Before undertaking any professional software project, it is essential to understand the true spirit and foundational concepts of software engineering. The word \"PROJECT\" signifies seven core pillars:"
    p.font.size = Pt(14)
    p.font.color.rgb = c_dark
    p.space_after = Pt(12)

    pillars = [
        ("‘P’ for Planning", "Systematic planning of requirements, design patterns, and database models."),
        ("‘R’ for Resource", "Leveraging modern frameworks, hardware, and scalable cloud databases."),
        ("‘O’ for Operation", "Ensuring smooth operational workflows for customers and administrators."),
        ("‘J’ for Joint Efforts", "Seamless team collaboration and pair-programming between developers."),
        ("‘E’ for Engineering", "Robust architectural implementation using MERN stack and clean code."),
        ("‘C’ for Communication", "Intuitive user interfaces, RESTful API integrations, and instant alerts."),
        ("‘T’ for Task of Working", "Delivering a functional, test-driven, responsive car showroom application.")
    ]
    for k, v in pillars:
        lp = ptf.add_paragraph()
        lp.text = f"• {k}: {v}"
        lp.font.size = Pt(12.5)
        lp.font.color.rgb = c_slate
        lp.space_after = Pt(4)

    lp = ptf.add_paragraph()
    lp.text = "\nWe are immensely delighted to present this project report on \"Dream Car Store\" to C. B. Patel Computer College. This project bridges theoretical computer application studies with industry-level full-stack development."
    lp.font.size = Pt(13)
    lp.font.color.rgb = c_dark

    # ==================== SLIDE 3: ACKNOWLEDGEMENT ====================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Acknowledgement")
    ak_box = s3.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.733), Inches(5.2))
    aktf = ak_box.text_frame
    aktf.word_wrap = True
    ak_text = (
        "Accomplishment of any major technical project demands the guidance, effort, and support of multiple individuals and mentors. "
        "We seize this opportune moment to convey our profound gratitude to all who contributed to the fruition of this project.\n\n"
        "First and foremost, we express our heartfelt gratitude to our internal project guide, Prof. Mulik Sir, for his invaluable guidance, "
        "continuous encouragement, critical insights, and technical direction throughout every phase of the project. His deep technical acumen "
        "and patient mentorship served as a constant beacon of inspiration.\n\n"
        "We also extend our earnest appreciation to our respected Principal Sir and the Department of Computer Applications at C. B. Patel "
        "Computer College for providing state-of-the-art computer laboratories, resources, and an encouraging academic environment.\n\n"
        "Lastly, our sincere thanks go to our parents, family members, batchmates, and well-wishers for their unwavering faith, moral support, "
        "and constant encouragement during this endeavor.\n\n"
        "Submitted respectfully by:\n"
        "• Rana Aditya\n"
        "• Mumbaiwala Madhav\n"
        "• Tanawala Harshil"
    )
    p = aktf.paragraphs[0]
    p.text = ak_text
    p.font.size = Pt(13)
    p.font.color.rgb = c_dark

    # ==================== SLIDE 4: ABSTRACT ====================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Project Abstract")
    ab_box = s4.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.733), Inches(5.2))
    abtf = ab_box.text_frame
    abtf.word_wrap = True
    ab_text = (
        "\"Dream Car Store\" is a modern, high-performance web-based Automobile Showroom and Dealership Management System developed "
        "to digitize luxury car buying and dealership inventory management. In the modern era, high-value automobile purchases require "
        "seamless digital showcases with high-resolution imagery, detailed technical specifications, price transparency, and frictionless checkout.\n\n"
        "The project consists of two dedicated, synchronized subsystems:\n"
        "1. Customer Showroom Portal: An intuitive e-commerce interface where registered clients can browse high-end vehicle models, "
        "filter by price, inspect performance specifications, manage an interactive shopping cart with stepper controls, and complete bookings "
        "via verified UPI IDs or Cash on Delivery/Handover.\n\n"
        "2. Admin Dealership Management Portal: A comprehensive administrative control center providing full lifecycle management of car inventory "
        "(adding new models with multer image processing, updating prices), tracking live customer orders with real-time delivery status, "
        "and managing registered customers with indexed tracking.\n\n"
        "Built using React 19, Vite, Node.js, Express, and MongoDB, the system eliminates traditional showroom paperwork, saves customer time, "
        "and guarantees 100% data accuracy and transactional security."
    )
    p = abtf.paragraphs[0]
    p.text = ab_text
    p.font.size = Pt(13)
    p.font.color.rgb = c_dark

    # ==================== SLIDE 5: TABLE OF CONTENTS ====================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Table of Contents (Index)")
    # 2 columns of index
    idx_col1 = s5.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    t1 = idx_col1.text_frame
    t1.word_wrap = True
    c1_items = [
        "1. Project Introduction & Profile",
        "2. Project Objectives & Core Goals",
        "3. System Category & User Modules (Admin, Customer, Visitor)",
        "4. Hardware & Software Requirements",
        "5. Technical Stack & Environment (React, Node, Express, Mongo)",
        "6. Analysis Report & Existing System Drawbacks",
        "7. Proposed System & Competitive Advantages"
    ]
    for i, itm in enumerate(c1_items):
        p = t1.paragraphs[0] if i == 0 else t1.add_paragraph()
        p.text = itm
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = c_dark
        p.space_after = Pt(12)

    idx_col2 = s5.shapes.add_textbox(Inches(6.8), Inches(1.6), Inches(5.6), Inches(5.2))
    t2 = idx_col2.text_frame
    t2.word_wrap = True
    c2_items = [
        "8. Data Flow Diagrams (Context Level 0 & Level 1 DFD)",
        "9. UML Diagrams & Process Specifications",
        "10. Data Dictionary & MongoDB Collections Schema",
        "11. User Interface Design & Live Portal Screenshots",
        "12. Core Source Code Implementation (Main Topics)",
        "13. Software Testing Matrix & Validation Cases",
        "14. System Limitations, Future Scope & References"
    ]
    for i, itm in enumerate(c2_items):
        p = t2.paragraphs[0] if i == 0 else t2.add_paragraph()
        p.text = itm
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = c_dark
        p.space_after = Pt(12)

    # ==================== SLIDE 6: PROJECT PROFILE ====================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "1.2 Project Profile")

    # Table for Project Profile
    rows, cols = 9, 2
    left, top, width, height = Inches(1.5), Inches(1.8), Inches(10.333), Inches(4.8)
    table_shape = s6.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(3.2)
    table.columns[1].width = Inches(7.133)

    profile_data = [
        ("Project Title", "Dream Car Store (Automobile Showroom & Management System)"),
        ("Project Category", "Full-Stack Web Development / Advanced Web Applications"),
        ("Project Duration", "B.C.A. Semester - 5 (Academic Year 2026 - 2027)"),
        ("Front-End Technologies", "React 19, Vite, Vanilla Modern CSS, Bootstrap 5"),
        ("Back-End Technologies", "Node.js, Express.js REST APIs, Multer File Engine"),
        ("Database Engine", "MongoDB 8.0 (NoSQL Database Server)"),
        ("Project Guide", "Prof. Mulik Sir (Assistant Professor, Dept of BCA)"),
        ("Submitted By", "1) Rana Aditya   2) Mumbaiwala Madhav   3) Tanawala Harshil (B.C.A. Sem-5)"),
        ("Submitted To", "C. B. Patel Computer College, Surat (Affiliated to VNSGU)")
    ]

    for r_idx, (k, v) in enumerate(profile_data):
        cell_k = table.cell(r_idx, 0)
        cell_v = table.cell(r_idx, 1)
        cell_k.fill.solid()
        cell_k.fill.fore_color.rgb = c_light
        cell_v.fill.solid()
        cell_v.fill.fore_color.rgb = c_white

        pk = cell_k.text_frame.paragraphs[0]
        pk.text = k
        pk.font.size = Pt(12)
        pk.font.bold = True
        pk.font.color.rgb = c_dark

        pv = cell_v.text_frame.paragraphs[0]
        pv.text = v
        pv.font.size = Pt(12)
        pv.font.color.rgb = c_slate

    # ==================== SLIDE 7: PROJECT OBJECTIVES ====================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "2.0 Project Objectives & Goals")
    box = s7.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.733), Inches(5.2))
    tf = box.text_frame
    tf.word_wrap = True

    objs = [
        ("Centralized Vehicle Showcase", "Provide customers with a 24x7 online luxury car catalog featuring high-definition vehicle imagery, transmission specs, fuel economy, and exact pricing."),
        ("Interactive Ordering & Real-Time Cart", "Allow clients to add cars, dynamically adjust purchase quantities with steppers, verify calculations, and reserve vehicles instantaneously."),
        ("Flexible & Frictionless Payment Integration", "Facilitate both digital UPI payments (with instantaneous UPI ID validation) and Cash on Handover without requiring complex physical check-in."),
        ("Automated Dealership Management", "Equip dealership managers with an administrative control dashboard to add, edit, and retire inventory in real time, review live bookings, and audit customer profiles."),
        ("Zero Paperwork & High Data Integrity", "Migrate manual ledger registrations into a robust MongoDB database, guaranteeing zero loss of transactional booking records.")
    ]
    for i, (title, desc) in enumerate(objs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"{i+1}. {title}: "
        p.font.bold = True
        p.font.size = Pt(13)
        p.font.color.rgb = c_blue
        p.space_before = Pt(8)

        run = p.add_run()
        run.text = desc
        run.font.bold = False
        run.font.color.rgb = c_dark

    # ==================== SLIDE 8: SYSTEM MODULES ====================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "3.0 System Category & User Modules")
    
    # 3 Module Cards
    modules = [
        ("ADMINISTRATOR", c_blue, [
            "Secure Dashboard Authentication",
            "Vehicle Catalog Management (Add/Edit Cars)",
            "Automated Multer Image Upload Engine",
            "Live Customer Booking Tracking",
            "Customer Registry Audit & Sequential Indexing"
        ]),
        ("REGISTERED CUSTOMER", c_dark, [
            "Personalized Account Registration & Login",
            "Browse Comprehensive Car Showroom",
            "Live Search & Dynamic Price Filtering",
            "Interactive 2-Column Cart with Stepper Qty",
            "Checkout via UPI or Cash on Handover",
            "Live Order Status & History Tracking"
        ]),
        ("VISITOR / GUEST", c_slate, [
            "Explore Featured Cars & Brand Models",
            "Inspect Technical Specifications",
            "View Transparent Dealership Pricing",
            "One-Click Prompt to Register & Book"
        ])
    ]

    for m_idx, (m_title, m_color, features) in enumerate(modules):
        x = Inches(0.8 + m_idx * 4.0)
        card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.8), Inches(3.7), Inches(5.0))
        card.fill.solid()
        card.fill.fore_color.rgb = c_light
        card.line.color.rgb = m_color
        card.line.width = Pt(2)

        tb = s8.shapes.add_textbox(x + Inches(0.2), Inches(2.0), Inches(3.3), Inches(4.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = m_title
        p.font.bold = True
        p.font.size = Pt(14)
        p.font.color.rgb = m_color
        p.space_after = Pt(10)

        for feat in features:
            fp = tf.add_paragraph()
            fp.text = f"✔ {feat}"
            fp.font.size = Pt(11.5)
            fp.font.color.rgb = c_dark
            fp.space_after = Pt(8)

    # ==================== SLIDE 9: HARDWARE & SOFTWARE ====================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "4.0 Tools & Technical Environment")

    # Left: Specs Table
    t_shape = s9.shapes.add_table(6, 2, Inches(0.8), Inches(1.8), Inches(5.5), Inches(4.8))
    table = t_shape.table
    table.columns[0].width = Inches(2.0)
    table.columns[1].width = Inches(3.5)
    env_data = [
        ("Processor", "Intel Core i5 / AMD Ryzen 5 or higher"),
        ("RAM", "8 GB DDR4 / DDR5 Recommended"),
        ("Storage", "SSD 256 GB or higher"),
        ("Operating System", "Windows 10 / 11, Linux, or macOS"),
        ("Node Runtime", "Node.js v18+ & NPM Package Manager"),
        ("Web Browser", "Google Chrome, Microsoft Edge, Brave")
    ]
    for r_idx, (k, v) in enumerate(env_data):
        c1, c2 = table.cell(r_idx, 0), table.cell(r_idx, 1)
        c1.fill.solid(); c1.fill.fore_color.rgb = c_light
        c2.fill.solid(); c2.fill.fore_color.rgb = c_white
        c1.text_frame.paragraphs[0].text = k
        c1.text_frame.paragraphs[0].font.bold = True
        c1.text_frame.paragraphs[0].font.size = Pt(11)
        c2.text_frame.paragraphs[0].text = v
        c2.text_frame.paragraphs[0].font.size = Pt(11)

    # Right: Architecture Text
    rb = s9.shapes.add_textbox(Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    rtf = rb.text_frame
    rtf.word_wrap = True
    rt_text = (
        "MERN Stack Architectural Highlights:\n\n"
        "• Front-End (React 19 + Vite):\n"
        "Lightning-fast SPA rendering with modular component hierarchy, custom HSL theme tokens, and dynamic CSS styling.\n\n"
        "• Back-End (Express.js & Node.js):\n"
        "Dual micro-services operating on ports 4000 (Customer Service) and 5000 (Admin Service) to ensure security and strict separation of concerns.\n\n"
        "• Database (MongoDB & Mongoose):\n"
        "Flexible, document-based NoSQL storage storing user registries, car models, shopping carts, and order histories with relational aggregation pipelines."
    )
    p = rtf.paragraphs[0]
    p.text = rt_text
    p.font.size = Pt(12)
    p.font.color.rgb = c_dark

    # ==================== SLIDE 10: DFD LEVEL 0 ====================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "5.1 Context Level DFD (Level 0)")
    if os.path.exists('diagrams/dfd_level0.png'):
        s10.shapes.add_picture('diagrams/dfd_level0.png', Inches(1.2), Inches(1.8), width=Inches(10.9))

    # ==================== SLIDE 11: DFD LEVEL 1 ====================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "5.2 Functional Modules DFD (Level 1)")
    if os.path.exists('diagrams/dfd_level1.png'):
        s11.shapes.add_picture('diagrams/dfd_level1.png', Inches(1.2), Inches(1.8), width=Inches(10.9))

    # ==================== SLIDE 12: UML USE CASE ====================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "5.3 UML Use Case Diagram")
    if os.path.exists('diagrams/uml_usecase.png'):
        s12.shapes.add_picture('diagrams/uml_usecase.png', Inches(1.2), Inches(1.8), width=Inches(10.9))

    # ==================== SLIDE 13: DATA DICTIONARY ====================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "5.4 Data Dictionary & MongoDB Schema")
    t_shape = s13.shapes.add_table(5, 4, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    table = t_shape.table
    table.columns[0].width = Inches(2.2)
    table.columns[1].width = Inches(2.5)
    table.columns[2].width = Inches(2.2)
    table.columns[3].width = Inches(4.833)

    headers = ["Collection Name", "Primary Key / ID", "Foreign Keys", "Description & Attributes"]
    for i, h in enumerate(headers):
        c = table.cell(0, i)
        c.fill.solid(); c.fill.fore_color.rgb = c_dark
        p = c.text_frame.paragraphs[0]
        p.text = h
        p.font.bold = True
        p.font.color.rgb = c_white
        p.font.size = Pt(11)

    schemas = [
        ("Product", "_id (ObjectId)", "None", "Stores car title (pname), description, pricing (price), and uploaded image filename (pimg)."),
        ("Register (User)", "_id (ObjectId)", "None", "Stores customer authentication details: name, email, password, gender, city, and profile photo."),
        ("Cart", "_id (ObjectId)", "pid (Product), uid (User)", "Maintains real-time active customer carts with multi-item quantities before final checkout."),
        ("Orders", "_id (ObjectId)", "pid (Product), uid (User)", "Records finalized vehicle bookings, payment_method (UPI / Cash), upi_id, and booking timestamp.")
    ]
    for r_idx, row in enumerate(schemas):
        for c_idx, val in enumerate(row):
            c = table.cell(r_idx + 1, c_idx)
            c.fill.solid()
            c.fill.fore_color.rgb = c_light if r_idx % 2 == 0 else c_white
            p = c.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(11)
            p.font.color.rgb = c_dark

    # ==================== SCREENSHOT SLIDES ====================
    screenshot_pages = [
        ("6.1 Customer Portal: Home Page", "screenshots/customer_home.png", "Hero showcase with luxury branding and quick showroom navigation."),
        ("6.2 Customer Portal: Product Catalog", "screenshots/customer_products.png", "Studio car showcase with dynamic search, price slider, and instant specifications."),
        ("6.3 Customer Portal: Product Details", "screenshots/customer_prod_details.png", "Detailed vehicle specifications, pricing, delivery guarantees, and 'Add to Cart' action."),
        ("6.4 Customer Portal: Redesigned 2-Column Cart", "screenshots/customer_cart.png", "Modern minimalist 2-column layout with [- 1 +] stepper controls, real-time totals, and UPI/Cash selector."),
        ("6.5 Customer Portal: Order Tracking", "screenshots/customer_orders.png", "Live customer order tracking displaying booked models, order timestamps, and payment verification."),
        ("6.6 Admin Portal: Inventory Management", "screenshots/admin_dashboard.png", "Full showroom vehicle catalog with real-time editing, price modification, and vehicle addition."),
        ("6.7 Admin Portal: Manage Registered Users", "screenshots/admin_users.png", "Auditing registered clients with newly integrated sequential index counting (No. 1, 2, 3...)."),
        ("6.8 Admin Portal: View Live Orders", "screenshots/admin_orders.png", "Administrative order monitoring with customer shipping locations, car previews, and payment types.")
    ]

    for title, img_path, caption in screenshot_pages:
        s = prs.slides.add_slide(blank_layout)
        add_header(s, title, "USER INTERFACE DESIGN REPORT")
        if os.path.exists(img_path):
            s.shapes.add_picture(img_path, Inches(1.5), Inches(1.6), width=Inches(10.333), height=Inches(4.8))
            
        c_box = s.shapes.add_textbox(Inches(1.5), Inches(6.55), Inches(10.333), Inches(0.5))
        cp = c_box.text_frame.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cp.text = f"Figure: {caption}"
        cp.font.size = Pt(11)
        cp.font.italic = True
    # ==================== CORE CODE HIGHLIGHT SLIDES ====================
    code_slides_data = [
        ("7.1 Core Source Code: Database Schemas (userModel.cjs)",
         "const mongoose = require('mongoose');\n\n"
         "// Showroom Car Catalog Schema\n"
         "const productSchema = new mongoose.Schema({\n"
         "  pname: { type: String, required: true },\n"
         "  pimg: { type: String, required: true },\n"
         "  description: { type: String, required: true },\n"
         "  price: { type: Number, required: true }\n"
         "});\n\n"
         "// User / Customer Registration Schema\n"
         "const register = new mongoose.Schema({\n"
         "  name: String, email: String, password: String,\n"
         "  gender: String, city: String, profile: String\n"
         "});\n\n"
         "// Active Shopping Cart & Booking Schema\n"
         "const cart = new mongoose.Schema({\n"
         "  order_date: { type: Date, default: Date.now },\n"
         "  pid: String, uid: String, status: { type: String, default: 'cart' },\n"
         "  payment_method: { type: String, default: 'UPI' },\n"
         "  upi_id: { type: String, default: 'dreamcar@upi' }\n"
         "});\n\n"
         "const Product = mongoose.model('product', productSchema, 'products');\n"
         "const Register = mongoose.model('register', register, 'registers');\n"
         "const Cart = mongoose.model('cart', cart, 'carts');\n"
         "module.exports = { Product, Register, Cart };"),

        ("7.2 Core Source Code: RESTful APIs & Cart Aggregation (server.cjs)",
         "// Relational Aggregation Pipeline for Shopping Cart\n"
         "const cartLookupPipeline = [\n"
         "  { $addFields: { uidObjectId: { $toObjectId: '$uid' }, pidObjectId: { $toObjectId: '$pid' } } },\n"
         "  { $lookup: { from: 'registers', localField: 'uidObjectId', foreignField: '_id', as: 'user_details' } },\n"
         "  { $lookup: { from: 'products', localField: 'pidObjectId', foreignField: '_id', as: 'product_details' } }\n"
         "];\n\n"
         "// Get Active Cart Items for Customer\n"
         "app.get('/cart/:id', async (req, res) => {\n"
         "  const { id } = req.params;\n"
         "  const cartdata = await Cart.aggregate([\n"
         "    { $match: { uid: id, $or: [{ status: 'cart' }, { status: { $exists: false } }] } },\n"
         "    ...cartLookupPipeline\n"
         "  ]);\n"
         "  res.status(200).send(cartdata);\n"
         "});\n\n"
         "// Finalize Booking & Place Order with Payment Method\n"
         "app.post('/placeOrder', async (req, res) => {\n"
         "  const { id, payment_method, upi_id } = req.body;\n"
         "  await Cart.updateMany(\n"
         "    { uid: id, $or: [{ status: 'cart' }, { status: { $exists: false } }] },\n"
         "    { $set: { status: 'ordered', order_date: Date.now(), payment_method, upi_id } }\n"
         "  );\n"
         "  res.status(200).json({ message: 'Order placed successfully' });\n"
         "});"),

        ("7.3 Core Source Code: Shopping Cart & Stepper Controller (Cart.jsx)",
         "// Interactive Quantity Stepper (+ / -)\n"
         "const handleQtyChange = (itemId, val) => {\n"
         "  const num = Math.max(1, parseInt(val, 10) || 1);\n"
         "  setQuantities((prev) => ({ ...prev, [itemId]: num }));\n"
         "};\n\n"
         "// Real-time Subtotal and Total Calculation\n"
         "const total = data.reduce((sum, item) => {\n"
         "  const product = item.product_details?.[0] || {};\n"
         "  const qty = quantities[item._id] || 1;\n"
         "  return sum + Number(product.price || 0) * qty;\n"
         "}, 0);\n\n"
         "// Place Order with Instant UPI Verification\n"
         "const handlePlaceOrder = async () => {\n"
         "  if (data.length === 0) return;\n"
         "  if (paymentMethod === 'UPI' && !upiId.trim()) {\n"
         "    showToast('Please enter your UPI ID', 'error'); return;\n"
         "  }\n"
         "  setPlacing(true);\n"
         "  await fetch('http://localhost:4000/placeOrder', {\n"
         "    method: 'POST',\n"
         "    headers: { 'Content-Type': 'application/json' },\n"
         "    body: JSON.stringify({ id: uid, payment_method: paymentMethod, upi_id: paymentMethod === 'UPI' ? upiId.trim() : null })\n"
         "  });\n"
         "  navigate('/orders');\n"
         "};"),

        ("7.4 Core Source Code: Admin User Sequential Indexing (Users.jsx)",
         "// Sequential Row Index Counting (No. 1, 2, 3...)\n"
         "<thead>\n"
         "  <tr>\n"
         "    <th style={{ width: '60px' }}>No.</th>\n"
         "    <th>Name</th>\n"
         "    <th>Email</th>\n"
         "    <th>Gender</th>\n"
         "    <th>City</th>\n"
         "  </tr>\n"
         "</thead>\n"
         "<tbody>\n"
         "  {users.map((user, index) => (\n"
         "    <tr key={user._id}>\n"
         "      <td className='fw-bold text-secondary'>{index + 1}</td>\n"
         "      <td className='fw-semibold'>{user.name}</td>\n"
         "      <td>{user.email}</td>\n"
         "      <td className='text-capitalize'>{user.gender || '-'}</td>\n"
         "      <td>{user.city || '-'}</td>\n"
         "    </tr>\n"
         "  ))}\n"
         "</tbody>")
    ]

    for title, code_str in code_slides_data:
        sc = prs.slides.add_slide(blank_layout)
        add_header(sc, title, "CORE SOURCE CODE IMPLEMENTATION")
        c_card = sc.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(11.733), Inches(5.3))
        c_card.fill.solid(); c_card.fill.fore_color.rgb = c_light
        c_card.line.color.rgb = c_border; c_card.line.width = Pt(1.5)

        tb = sc.shapes.add_textbox(Inches(1.1), Inches(1.8), Inches(11.133), Inches(4.9))
        tf = tb.text_frame
        tf.word_wrap = True
        for line in code_str.split('\n'):
            p = tf.add_paragraph() if tf.paragraphs[0].text else tf.paragraphs[0]
            p.text = line
            p.font.name = 'Consolas'
            p.font.size = Pt(9.5)
            p.font.color.rgb = c_dark

    # ==================== SLIDE: TEST CASES ====================
    st = prs.slides.add_slide(blank_layout)
    add_header(st, "8.1 Software Test Case Design Matrix")
    t_shape = st.shapes.add_table(6, 5, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    table = t_shape.table
    table.columns[0].width = Inches(1.0)
    table.columns[1].width = Inches(2.2)
    table.columns[2].width = Inches(3.0)
    table.columns[3].width = Inches(3.0)
    table.columns[4].width = Inches(2.533)

    t_headers = ["Test #", "Module Under Test", "Input / Action", "Expected Result", "Status"]
    for i, h in enumerate(t_headers):
        c = table.cell(0, i)
        c.fill.solid(); c.fill.fore_color.rgb = c_dark
        p = c.text_frame.paragraphs[0]
        p.text = h
        p.font.bold = True
        p.font.color.rgb = c_white
        p.font.size = Pt(11)

    t_cases = [
        ("TC-01", "User Authentication", "Submit valid email & password", "Store JWT/UID session and redirect to Home", "PASSED"),
        ("TC-02", "Inventory Multer Upload", "Upload PNG car image with title & price", "Save image to /uploads and render in showroom", "PASSED"),
        ("TC-03", "Cart Stepper Controller", "Click '+' button on car item card", "Quantity increments and recalculates subtotal instantly", "PASSED"),
        ("TC-04", "UPI Payment Validation", "Select UPI and submit with blank ID", "Validation error toast displayed; halts order", "PASSED"),
        ("TC-05", "Sequential Users Table", "Admin navigates to /users", "Displays customers indexed with No. (1, 2, 3...)", "PASSED")
    ]
    for r_idx, row in enumerate(t_cases):
        for c_idx, val in enumerate(row):
            c = table.cell(r_idx + 1, c_idx)
            c.fill.solid()
            c.fill.fore_color.rgb = c_light if r_idx % 2 == 0 else c_white
            p = c.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(11)
            p.font.color.rgb = RGBColor(22, 163, 74) if val == "PASSED" else c_dark
            if val == "PASSED":
                p.font.bold = True

    # ==================== SLIDE: LIMITATIONS & FUTURE SCOPE ====================
    slf = prs.slides.add_slide(blank_layout)
    add_header(slf, "8.0 Limitations & Future Enhancements")
    l_box = slf.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    ltf = l_box.text_frame
    ltf.word_wrap = True
    lp = ltf.paragraphs[0]
    lp.text = "Current System Limitations:"
    lp.font.bold = True
    lp.font.size = Pt(14)
    lp.font.color.rgb = RGBColor(220, 38, 38)
    lp.space_after = Pt(10)

    limits = [
        "Single-Currency Support: Supports Indian Rupees (INR) primarily.",
        "Simulated Payment Gateway: Live UPI ID capture rather than bank webhook callbacks.",
        "Physical Inspection Scheduling: Appointment booking is offline."
    ]
    for lim in limits:
        p = ltf.add_paragraph()
        p.text = f"• {lim}"
        p.font.size = Pt(12)
        p.font.color.rgb = c_dark
        p.space_after = Pt(8)

    f_box = slf.shapes.add_textbox(Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
    ftf = f_box.text_frame
    ftf.word_wrap = True
    fp = ftf.paragraphs[0]
    fp.text = "Proposed Future Enhancements:"
    fp.font.bold = True
    fp.font.size = Pt(14)
    fp.font.color.rgb = RGBColor(22, 163, 74)
    fp.space_after = Pt(10)

    enhancements = [
        "Razorpay / Stripe Gateway: Direct credit card, debit card, and net-banking checkout.",
        "360-Degree Interactive 3D Car View: WebGL rendering of car interiors and exteriors.",
        "AI Chatbot Concierge: Automated recommendations based on client budget and driving habits.",
        "Mobile App Version: React Native companion app for iOS and Android."
    ]
    for enh in enhancements:
        p = ftf.add_paragraph()
        p.text = f"• {enh}"
        p.font.size = Pt(12)
        p.font.color.rgb = c_dark
        p.space_after = Pt(8)

    # ==================== SLIDE: REFERENCES ====================
    sr = prs.slides.add_slide(blank_layout)
    add_header(sr, "9.0 References & Bibliography")
    r_box = sr.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    rtf = r_box.text_frame
    rtf.word_wrap = True

    refs = [
        ("React Documentation", "https://react.dev/ - Modern Component Architecture, Hooks and State Management."),
        ("Node.js & Express Manual", "https://expressjs.com/ - REST API Routing, Middleware, and CORS Architecture."),
        ("MongoDB University Documentation", "https://www.mongodb.com/docs/ - Schema Design, Aggregation Pipelines."),
        ("Bootstrap 5 Official Docs", "https://getbootstrap.com/ - Responsive Grids and Utility Classes."),
        ("Software Engineering: A Practitioner's Approach", "Roger S. Pressman, 8th Edition, McGraw-Hill Education."),
        ("Full Stack React Projects", "Daniel Bugl, Packt Publishing.")
    ]
    for i, (title, link) in enumerate(refs):
        p = rtf.paragraphs[0] if i == 0 else rtf.add_paragraph()
        p.text = f"[{i+1}] {title}: "
        p.font.bold = True
        p.font.size = Pt(13)
        p.font.color.rgb = c_blue
        p.space_before = Pt(8)

        run = p.add_run()
        run.text = link
        run.font.bold = False
        run.font.color.rgb = c_dark

    output_path = "Dream_Car_Store_Project_Documentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved successfully to {output_path} with {len(prs.slides)} slides!")

create_pptx()
