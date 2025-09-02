from email.message import EmailMessage

from pydantic import EmailStr


def create_booking_conf_tamplate(
    booking: dict,
    email_to: EmailStr
):
    email = EmailMessage()
    email["Subject"] = "Confirmation booking"
    email["From"] = "test@test.com"
    email["To"] = email_to

    email.set_content(
        f"""
            <h1>Confirm your booking at localhost:8000/bookings</h1>
            You are confirm hotel with {booking["date_from"]} on {booking["date_to"]}
        """
    )
