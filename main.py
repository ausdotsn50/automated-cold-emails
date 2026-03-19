#!/usr/bin/env python3
import os
from dotenv import load_dotenv
from email.message import EmailMessage
import smtplib

# Load variables from .env file
load_dotenv()

SENDER_EMAIL = os.getenv('SENDER_EMAIL')
SENDER_PASS = os.getenv('SENDER_PASS')
RECEIVER_EMAIL = os.getenv('RECEIVER_EMAIL')

s = smtplib.SMTP('smtp.gmail.com', 587) # creates SMTP session
s.starttls() # start TLS for security
s.login(SENDER_EMAIL, SENDER_PASS) # Authentication

textfile="message.txt"

# Parse msg from txt file
with open(textfile) as fp:
    # Create a text/plain message
    msg = EmailMessage()
    msg.set_content(fp.read())

# me == the sender's email address
# you == the recipient's email address
msg['Subject'] = f'The contents of {textfile}'
msg['From'] = SENDER_EMAIL
msg['To'] = RECEIVER_EMAIL

# sending the mail
s.send_message(msg)
# terminating the session
s.quit()

"""
def main():
    print("Hello, world")

if __name__ == "__main__":
    main()
"""