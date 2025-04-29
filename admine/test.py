import smtplib
from email.message import EmailMessage
class a:
    def send_email(sender_email, app_password, receiver_email, subject, body):
        # Create email message
        msg = EmailMessage()
        msg['Subject'] = subject
        msg['From'] = sender_email
        msg['To'] = receiver_email
        msg.set_content(body)

        # Gmail SMTP configuration
        smtp_server = 'smtp.gmail.com'
        smtp_port = 587

        try:
            with smtplib.SMTP(smtp_server, smtp_port) as smtp:
                smtp.ehlo()
                smtp.starttls()
                smtp.login(sender_email, app_password)
                smtp.send_message(msg)
                print("✅ Email sent successfully!")
        except Exception as e:
            print(f"❌ Failed to send email: {e}")

    # Example usage:
    send_email(
        sender_email='priyaelgoss@gmail.com',
        app_password='lojn wvwy gryn oeaj',
        receiver_email='',
        subject='Test Email from Python',
        body='Hello! This is a test email sent from Python without using .env.'
    )
obj=a
a.send_email()
