from pydantic import EmailStr

from app.tasks._celery import celery_app
from app.tasks.email_templates import create_booking_conf_tamplate

from PIL import Image
from pathlib import Path
import smtplib


@celery_app.task
def process_picture(path: str):
    image_path = Path(path)
    image = Image.open(image_path)
    image_resized_1000_500 = image.resize((1000, 500))
    image_resized_200_100 = image.resize((200, 100))
    image_resized_1000_500.save(f"app/static/images/resized_1000_500{image_path.name}")
    image_resized_200_100.save(f"app/static/images/resized_200_100{image_path.name}")


# @celery_app.task
# def send_booking_conf_email(
#     booking: dict,
#     email_to: EmailStr,
# ):
#     email_to_mock = "maratwien@gmail.com"
#     msg_context = create_booking_conf_tamplate(booking=booking, email_to=email_to_mock)
#
#     with smtplib.SMTP("smtp.gmail.com", 465) as server:
#         server.login("maratwien@gmail.com", "vfuvfhfn007")
#         server.send_message(msg_context)
