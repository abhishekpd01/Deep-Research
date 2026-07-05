from config import function_tool
from tools.messenger import send_email, push

@function_tool
def send_email_tool(subject: str, text_body: str, html_body: str) -> str:
    """
    Send out an email with the given subject and body to all sales prospects
    
    Args:
        subject: The subject of the email
        text_body: The body of the email as plain text
        html_body: The HTML body of the email
    """

    try:
        send_email(subject, text_body, html_body)
        
        return "Email Send Successfully!"
    except Exception as e:
        print(f"Error Occurred while shooting email: {e}")
        print(f"Falling back to Push Notification!")
        push(f"Subject: {subject}\n\n{text_body}")
        
        return "Notification Sent!"