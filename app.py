from utils import email, my_password, modify, read_file
from build_html import build_birthday_email
from send import send_birthday_email
import os


def main():
    content = modify(read_file("data/Birthday_Wish_Template.txt"), "chioma")
    #print(content)
    html = build_birthday_email(name="ifeanyi", body_text=content, sender_name="chioma")
    #print(html)
    send_birthday_email("zuluikeifeanyi@gmail.com", "Happy Birthday, Bro 🎉", html, "Mercychioma427@gmail.com", os.getenv("my_password"))
    main()