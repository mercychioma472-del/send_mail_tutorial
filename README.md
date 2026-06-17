**Project Overview**

- **What this is:** A small Python project that builds a polished HTML birthday email from a plain-text template and sends it via SMTP.
- **Primary files:** [app.py](app.py), [build_html.py](build_html.py), [send.py](send.py), [utils.py](utils.py), templates in [Data/Birthday_Wish_Template.txt](Data/Birthday_Wish_Template.txt).

**Features**

- **HTML email builder:** `build_birthday_email(name, body_text, sender_name)` produces a full HTML email with a header/banner and styled body.
- **SMTP sender:** `send_birthday_email(...)` sends the composed HTML via SMTP (defaults to Gmail/STARTTLS).
- **Template-driven:** Uses `Data/Birthday_Wish_Template.txt` for message content and `Data/products.csv` as an example dataset included in the repo.

**Quick start (Windows / PowerShell)**

- Create and activate a virtual environment, then install the dependency for environment variables:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install python-dotenv
```

- Add your credentials to a `.env` file at the project root with at least:

```
my_email=you@example.com
my_password=YOUR_SMTP_PASSWORD_OR_APP_PASSWORD
```

**Generate an HTML preview (recommended)**

Create a small script `preview.py` (next to the project root) with the following content and run it to produce `output/email_preview.html`:

```python
from build_html import build_birthday_email
from utils import read_file, modify
import os

os.makedirs('output', exist_ok=True)
content = modify(read_file('Data/Birthday_Wish_Template.txt'), 'ifeanyi', 'YourName')
html = build_birthday_email('ifeanyi', content, 'YourName')
with open('output/email_preview.html', 'w', encoding='utf-8') as f:
	f.write(html)

print('Wrote output/email_preview.html')
```

Run:

```powershell
python preview.py
```

Open `output/email_preview.html` in a browser to see the rendered email.

**Capture an output image (screenshot)**

Options to create a PNG/JPEG of the rendered HTML:

- Manual: open `output/email_preview.html` in your browser and take a screenshot. Save to `assets/output.png`.
- CLI: install `wkhtmltopdf`/`wkhtmltoimage` and run:

```powershell
wkhtmltoimage output/email_preview.html assets/output.png
```

- Programmatic (headless Chromium): use a small Playwright or Puppeteer script to open the HTML and capture a screenshot.

After you save the screenshot as `assets/output.png`, include it in this README by placing the file at `assets/output.png` (create `assets/` if needed). Example (already embedded if you add the file):

![Email preview](assets/output.png)

**Send the email**

- Use `app.py` to wire everything together. `app.py` demonstrates reading the template, building HTML, and calling `send_birthday_email()`.
- Important: `send_birthday_email()` uses SMTP. For Gmail you must use an App Password or enable SMTP properly for the account.

Example (run manually after setting `.env`):

```powershell
python app.py
```

**Notes & gotchas**

- File paths: the project uses `Data/` directory. Some example calls in `app.py` refer to `data/` (lowercase). Ensure paths match (use `Data/Birthday_Wish_Template.txt`).
- `utils.py` uses `python-dotenv` to load `.env` values for `my_email` and `my_password`.
- `send.py` logs in to the SMTP server and sends a multipart (plain + HTML) message.

**Files of interest**

- [build_html.py](build_html.py): HTML builder and style template.
- [send.py](send.py): SMTP send logic via `smtplib`.
- [utils.py](utils.py): small helpers to load templates and environment values.
- [Data/Birthday_Wish_Template.txt](Data/Birthday_Wish_Template.txt): default message template with placeholders `[NAME]` and `[YOUR NAME]`.

**If you want, I can:**

- generate `preview.py` for you and run it here to produce `output/email_preview.html` and a screenshot, or
- update `app.py` to fix the `data/` vs `Data/` path inconsistency.

---
Small, clear instructions — tell me which follow-up you want (generate preview, add screenshot, or fix paths).
