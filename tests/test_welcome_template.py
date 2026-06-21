from jinja2 import Environment, FileSystemLoader, select_autoescape
import os


def template_env():
    templates_path = os.path.join(os.path.dirname(__file__), "..", "templates")
    return Environment(
        loader=FileSystemLoader(templates_path),
        autoescape=select_autoescape(["html", "xml"]),
    )


def test_welcome_renders():
    env = template_env()
    template = env.get_template("emails/welcome.html")
    ctx = {"user_name": "Alicja", "activation_link": "https://ex.com/act", "support_email": "support@example.com"}
    out = template.render(**ctx)
    assert "Witaj Alicja" in out or "Witaj" in out
    assert "Aktywuj konto" in out
