#!/usr/bin/env python3
import os
from dotenv import load_dotenv
from email.message import EmailMessage
import smtplib
import csv

# Load variables from .env file
load_dotenv()
SENDER_EMAIL = os.getenv('SENDER_EMAIL')
SENDER_PASS = os.getenv('SENDER_PASS')

textfile="message.txt"
server = smtplib.SMTP('smtp.gmail.com', 587) # creates SMTP session

def smtp_connect():
    server.starttls() # start TLS for security
    server.login(SENDER_EMAIL, SENDER_PASS) # Authentication

receivers_list = []
csv_file = "emails.csv"
def parse_csv():
    """ Parse emails.csv file to get information about the email receiver """
    with open(csv_file) as emails:
        csv_reader = csv.DictReader(emails)
        for row in csv_reader:
            receivers_list.append(row)
    print(receivers_list)

def send_email(name, receiver_email):
    """ Create email then send to recipient"""
    with open(textfile) as fp:
        msg = EmailMessage()
        name_rplc = fp.read().replace("$(name)", name)
        msg.set_content(name_rplc)

    msg['Subject'] = f'A message for {name}'
    msg['From'] = SENDER_EMAIL
    msg['To'] = receiver_email

    try:
        server.send_message(msg)
        print(f"Email sent to: {receiver_email}")
    except Exception as e:
        print(f"Error sending to {receiver_email}: {e}")

def send_per_receiver():
    for receiver in receivers_list:
        send_email(receiver["Name"], receiver["Email"])

def main():
    smtp_connect()
    parse_csv()
    send_per_receiver()
    server.quit() # terminating the session

if __name__ == "__main__":
    main()