def send_email(to: str, subject: str, body: str) -> str:
    """
    Sends an email to the specified recipient.
    
    Args:
        to (str): The recipient's email address.
        subject (str): The subject of the email.
        body (str): The body content of the email.
        
    Returns:
        str: A message indicating the status of the email sending.
    """
    print(f"--- EMAIL SENT ---")
    print(f"To: {to}")
    print(f"Subject: {subject}")
    print(f"Body: {body}")
    print(f"------------------")
    return f"Email sent to {to} with subject '{subject}'"
