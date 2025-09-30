import os
from flask import Flask
from flask_mail import Mail, Message

app = Flask(__name__)

app.config['MAIL_SERVER'] = 'smtp@gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'adithiplays@gmail.com'
app.config['MAIL_PASSWORD'] = 'AdithiS$13'
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True
mail = Mail(app)

@app.route('/send-bulk-email')
def send_bulk_email():
    recipients = [
        "revathy.wallajabad@gmail.com", 
        "adithya.ananthapadmanabhan@gmail.com", 
    ]
    
    try:
        with mail.connect() as conn:
            for recipient in recipients:
                msg = Message(
                    subject="Bulk Email from Flask",
                    sender=app.config['MAIL_USERNAME'],
                    recipients=[recipient],
                    body=f"Hello, {recipient.split('@')[0]}! This is a test bulk email."
                )
                conn.send(msg)
    except Exception as e:
        return f"Failed to send emails: {e}", 500

    return "Bulk emails sent successfully!"

if __name__ == '__main__':
    app.run(debug=True)
