import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import datetime
from flask_mail import Mail, Message

app = Flask(__name__)
CORS(app) # Allows your HTML site to talk to this Python server

# Email Configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'  # Mail Provider
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD')                # Gmail App Password
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('MAIL_USERNAME')
mail = Mail(app)
owner_email = os.environ.get('MAIL_USERNAME')

# Define the scope required to view and manage Google Drive / Sheets files
scope = [
    "https://googleapis.com",
    "https://googleapis.com"
]

@app.route("/", methods=["GET"])
def index():
    return "API is working fine . . ."

@app.route("/contact", methods=["POST"])
def contact():
    try:
        data = request.json
        if (not data):
            return jsonify({"success": False, "error": "Missing payload"}), 400
        name, email, subject, message = data.get("name"), data.get("email"), data.get("subject"), data.get("message")
        send_email(name, email, subject, message)
        print(name, email, subject, message)
        return jsonify({"success": True, "message": "Message sent successfully!"}), 200
    except Exception as e:
        print("Error:", e)
        return jsonify({"success": False, "error": str(e)}), 500

def send_email(name, email, subject, message):
    msg = Message("New Contact Message from Portfolio",
                  sender=owner_email,
                  recipients=[owner_email])
    msg.html = f"""
    <html>
        <body style="font-family: 'Segoe UI', Arial, sans-serif; background-color: #f4f6f8; padding: 20px; color: #333333;">
            <div style="max-width: 600px; margin: 0 auto; background-color: #ffffff; border-radius: 8px; padding: 30px; box-shadow: 0 4px 10px rgba(0,0,0,0.05); border: 1px solid #e1e4e8;">
                
                <h2 style="color: #4a674f; margin-top: 0; border-bottom: 2px solid #f0f2f5; padding-bottom: 15px;">
                    📬 Hey Shahzada Moon! Someone wants to contact you.
                </h2>
                
                <p style="font-size: 15px; line-height: 1.6; color: #555555;">
                    You have received a new message through your portfolio contact form. Details are below:
                </p>
                
                <div style="background-color: #f8fafc; border-left: 4px solid #4a674f; padding: 20px; border-radius: 4px; margin: 25px 0;">
                    <table style="width: 100%; border-collapse: collapse; font-size: 14px;">
                        <tr>
                            <td style="padding: 6px 0; font-weight: bold; color: #666666; width: 40%;">👤 Name:</td>
                            <td style="padding: 6px 0; color: #111111;">{name}</td>
                        </tr>
                        <tr>
                            <td style="padding: 6px 0; font-weight: bold; color: #666666;">✉️ Email Address:</td>
                            <td style="padding: 6px 0; color: #111111;"><a href="mailto:{email}" style="color: #4a674f; text-decoration: none;">{email}</a></td>
                        </tr>
                        <tr>
                            <td style="padding: 6px 0; font-weight: bold; color: #666666;">📌 Subject:</td>
                            <td style="padding: 6px 0; color: #111111; font-weight: 600;">{subject}</td>
                        </tr>
                        <tr>
                            <td style="padding: 12px 0 6px 0; font-weight: bold; color: #666666; vertical-align: top;">💬 Message:</td>
                            <td style="padding: 12px 0 6px 0; color: #444444; font-style: italic; line-height: 1.4;">"{message}"</td>
                        </tr>
                    </table>
                </div>
                
                <p style="font-size: 12px; color: #999999; text-align: center; margin-top: 30px; border-top: 1px solid #f0f2f5; padding-top: 15px;">
                    This is an automated notification from your portfolio website contact form.
                </p>
            </div>
        </body>
    </html>
    """
    mail.send(msg)
    print("Mail sent successfully!")
    return "Mail Sent Successfully!"


if __name__ == '__main__':
    app.run(debug=True, port=5000)
