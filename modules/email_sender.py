# -*- coding: utf-8 -*-
"""
Created on Sat May  9 19:47:01 2026

@author: ADMIN
"""

import smtplib
from email.message import EmailMessage
from pathlib import Path

# Email Credentials
sender_email = "mishrakasturi621@gmail.com"
sender_password = "fdfq fuvk egoe mnsn"
# Receiver Email
receiver_email = input("Enter Receiver Email: ")

# Create Email
msg = EmailMessage()

msg["Subject"] = "Business Invoice"
msg["From"] = sender_email
msg["To"] = receiver_email

msg.set_content("Hello,\n\nPlease find the attached invoice.\n\nThank You!")

# Connect to Gmail Server
server = smtplib.SMTP("smtp.gmail.com", 587)

server.starttls()

# Login
server.login(sender_email, sender_password)

# Attach PDF Invoice
file_path = Path(
    r"C:\Users\ADMIN\Desktop\project\business_automation_suite\invoices\invoice_1001.pdf"
)

with open(file_path, "rb") as file:
    file_data = file.read()
    file_name = file_path.name

msg.add_attachment(
    file_data,
    maintype="application",
    subtype="pdf",
    filename=file_name
)

# Send Email
server.send_message(msg)

# Close Server
server.quit()

print("Email Sent Successfully!")