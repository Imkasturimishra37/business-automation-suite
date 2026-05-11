# -*- coding: utf-8 -*-
"""
Created on Sat May  9 19:24:15 2026

@author: ADMIN
"""

from reportlab.pdfgen import canvas
from datetime import datetime

# Invoice ID Input
invoice_id = input("Enter Invoice ID: ")

# Dynamic PDF Creation
pdf = canvas.Canvas(
    rf"C:\Users\ADMIN\Desktop\project\business_automation_suite\invoices\invoice_{invoice_id}.pdf"
)

# Title
pdf.setFont("Helvetica-Bold", 20)
pdf.drawString(200, 800, "BUSINESS INVOICE")
pdf.drawString(200, 800, "BUSINESS INVOICE")
# Company Name
pdf.setFont("Helvetica-Bold", 14)
pdf.drawString(100, 770, "TechNova Solutions")

# Current Date
current_date = datetime.now().strftime("%d-%m-%Y")

pdf.setFont("Helvetica", 12)
pdf.drawString(400, 770, f"Date: {current_date}")

# Invoice Details Font
pdf.setFont("Helvetica", 12)

# User Inputs
customer_name = input("Enter Customer Name: ")
product = input("Enter Product Name: ")
quantity = input("Enter Quantity: ")
amount = float(input("Enter Total Amount: "))

# GST Calculation (18%)
gst = amount * 0.18

# Final Amount
final_amount = amount + gst

# Display on PDF
pdf.drawString(100, 750, f"Invoice ID: {invoice_id}")
pdf.drawString(100, 720, f"Customer Name: {customer_name}")
pdf.drawString(100, 690, f"Product: {product}")
pdf.drawString(100, 660, f"Quantity: {quantity}")
pdf.drawString(100, 630, f"Total Amount: {amount}")
pdf.drawString(100, 600, f"GST (18%): {gst}")

pdf.drawString(100, 570, f"Final Amount: {final_amount}")
# Thank You Message
pdf.setFont("Helvetica-Bold", 14)

pdf.drawString(150, 500, "Thank You For Your Business!")

pdf.setFont("Helvetica", 12)

pdf.drawString(120, 470, "For support contact: support@technova.com")

# Save PDF
pdf.save()

print("Invoice Generated Successfully!")


