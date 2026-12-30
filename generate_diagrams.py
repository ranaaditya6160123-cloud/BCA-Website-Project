import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs('diagrams', exist_ok=True)

def get_font(size, bold=False):
    try:
        # Try standard Windows Arial font
        font_path = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
        return ImageFont.truetype(font_path, size)
    except Exception:
        return ImageFont.load_default()

# 1. Context Level DFD (Level 0)
def create_level0_dfd():
    img = Image.new('RGB', (1000, 500), color='#ffffff')
    draw = ImageDraw.Draw(img)
    f_title = get_font(20, True)
    f_box = get_font(14, True)
    f_text = get_font(11, False)

    # Title
    draw.text((320, 25), "Context Level DFD (Level 0) - Dream Car Store", fill='#0f172a', font=f_title)

    # Central Process Circle
    cx, cy, r = 500, 250, 110
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill='#f8fafc', outline='#0284c7', width=3)
    draw.text((cx-75, cy-25), "0.0\nDream Car Store\nSystem", fill='#0f172a', font=f_box, align='center')

    # External Entity: Customer (Left)
    draw.rectangle([80, 180, 260, 320], fill='#eff6ff', outline='#2563eb', width=2)
    draw.text((120, 235), "CUSTOMER", fill='#1e3a8a', font=f_box)

    # External Entity: Admin (Right)
    draw.rectangle([740, 180, 920, 320], fill='#f0fdf4', outline='#16a34a', width=2)
    draw.text((795, 235), "ADMIN", fill='#14532d', font=f_box)

    # Arrows Customer -> System
    draw.line([(260, 215), (390, 215)], fill='#2563eb', width=2)
    draw.polygon([(390, 215), (380, 210), (380, 220)], fill='#2563eb')
    draw.text((275, 195), "Register / Search / Order", fill='#1e293b', font=f_text)

    # Arrows System -> Customer
    draw.line([(390, 285), (260, 285)], fill='#2563eb', width=2)
    draw.polygon([(260, 285), (270, 280), (270, 290)], fill='#2563eb')
    draw.text((270, 290), "Cars Catalog / Invoice / Status", fill='#1e293b', font=f_text)

    # Arrows Admin -> System
    draw.line([(740, 215), (610, 215)], fill='#16a34a', width=2)
    draw.polygon([(610, 215), (620, 210), (620, 220)], fill='#16a34a')
    draw.text((620, 195), "Add/Update Cars / Login", fill='#1e293b', font=f_text)

    # Arrows System -> Admin
    draw.line([(610, 285), (740, 285)], fill='#16a34a', width=2)
    draw.polygon([(740, 285), (730, 280), (730, 290)], fill='#16a34a')
    draw.text((625, 290), "Orders Data / User Reports", fill='#1e293b', font=f_text)

    img.save('diagrams/dfd_level0.png')
    print("dfd_level0.png created")

# 2. DFD Level 1 (Customer & Admin Workflows)
def create_level1_dfd():
    img = Image.new('RGB', (1000, 600), color='#ffffff')
    draw = ImageDraw.Draw(img)
    f_title = get_font(20, True)
    f_box = get_font(13, True)
    f_text = get_font(11, False)

    draw.text((310, 20), "Level 1 DFD - Functional Modules Breakdown", fill='#0f172a', font=f_title)

    # Entities
    draw.rectangle([50, 240, 180, 320], fill='#eff6ff', outline='#2563eb', width=2)
    draw.text((75, 270), "Customer", fill='#1e3a8a', font=f_box)

    draw.rectangle([820, 240, 950, 320], fill='#f0fdf4', outline='#16a34a', width=2)
    draw.text((860, 270), "Admin", fill='#14532d', font=f_box)

    # Processes
    processes = [
        ("1.0 Authentication", 320, 100),
        ("2.0 Browse & Search Cars", 550, 100),
        ("3.0 Cart Management", 320, 260),
        ("4.0 Order Placement & Payment", 550, 260),
        ("5.0 Inventory Management", 320, 420),
        ("6.0 Manage Users & Orders", 550, 420),
    ]

    for title, x, y in processes:
        draw.rounded_rectangle([x, y, x+180, y+70], radius=8, fill='#f8fafc', outline='#3b82f6', width=2)
        draw.text((x+15, y+25), title, fill='#0f172a', font=f_box)

    # Draw lines connecting
    draw.line([(180, 260), (320, 140)], fill='#94a3b8', width=2)
    draw.line([(180, 280), (320, 290)], fill='#94a3b8', width=2)
    draw.line([(500, 295), (550, 295)], fill='#94a3b8', width=2)
    draw.line([(820, 270), (500, 450)], fill='#94a3b8', width=2)
    draw.line([(820, 290), (730, 450)], fill='#94a3b8', width=2)

    img.save('diagrams/dfd_level1.png')
    print("dfd_level1.png created")

# 3. UML Use Case Diagram
def create_uml_usecase():
    img = Image.new('RGB', (1000, 600), color='#ffffff')
    draw = ImageDraw.Draw(img)
    f_title = get_font(20, True)
    f_box = get_font(13, True)
    f_text = get_font(11, False)

    draw.text((340, 20), "UML Use Case Diagram - Dream Car Store", fill='#0f172a', font=f_title)

    # Boundary Box
    draw.rectangle([260, 70, 740, 560], outline='#cbd5e1', width=2)
    draw.text((430, 80), "Dream Car Store System", fill='#64748b', font=f_text)

    # Actor: Customer
    draw.ellipse([80, 220, 120, 260], fill='#e2e8f0', outline='#0f172a', width=2) # Head
    draw.line([(100, 260), (100, 330)], fill='#0f172a', width=2) # Body
    draw.line([(70, 285), (130, 285)], fill='#0f172a', width=2) # Arms
    draw.line([(100, 330), (75, 380)], fill='#0f172a', width=2) # Left leg
    draw.line([(100, 330), (125, 380)], fill='#0f172a', width=2) # Right leg
    draw.text((70, 395), "Customer", fill='#0f172a', font=f_box)

    # Actor: Admin
    draw.ellipse([880, 220, 920, 260], fill='#e2e8f0', outline='#0f172a', width=2)
    draw.line([(900, 260), (900, 330)], fill='#0f172a', width=2)
    draw.line([(870, 285), (930, 285)], fill='#0f172a', width=2)
    draw.line([(900, 330), (875, 380)], fill='#0f172a', width=2)
    draw.line([(900, 330), (925, 380)], fill='#0f172a', width=2)
    draw.text((880, 395), "Admin", fill='#0f172a', font=f_box)

    use_cases = [
        ("Register & Login Account", 320, 120),
        ("Browse & Filter Car Models", 320, 180),
        ("Add Cars to Cart & Adjust Qty", 320, 240),
        ("Place Order (UPI / Cash)", 320, 300),
        ("View Order History", 320, 360),
        ("Manage Cars & Pricing", 480, 420),
        ("View & Track Bookings", 480, 480),
        ("Manage Registered Users", 480, 200),
    ]

    for uc_text, x, y in use_cases:
        draw.ellipse([x, y, x+220, y+45], fill='#f0f9ff', outline='#0284c7', width=2)
        draw.text((x+20, y+14), uc_text, fill='#0f172a', font=f_text)

    # Customer connects to uc 0-4
    for i in range(5):
        _, x, y = use_cases[i]
        draw.line([(140, 290), (x, y+22)], fill='#94a3b8', width=1)

    # Admin connects to uc 5-7
    for i in [5, 6, 7]:
        _, x, y = use_cases[i]
        draw.line([(860, 290), (x+220, y+22)], fill='#94a3b8', width=1)

    img.save('diagrams/uml_usecase.png')
    print("uml_usecase.png created")

create_level0_dfd()
create_level1_dfd()
create_uml_usecase()
