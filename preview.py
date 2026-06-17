from build_html import build_birthday_email
from utils import read_file, modify
import os

def main():
    os.makedirs('output', exist_ok=True)
    content = modify(read_file('Data/Birthday_Wish_Template.txt'), 'ifeanyi', 'YourName')
    html = build_birthday_email('ifeanyi', content, 'YourName')
    out_path = os.path.join('output', 'email_preview.html')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Wrote {out_path}')

if __name__ == '__main__':
    main()
