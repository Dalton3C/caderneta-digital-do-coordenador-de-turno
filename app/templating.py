from pathlib import Path

from fastapi.templating import Jinja2Templates

from app.flash import pop_flash

BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")
templates.env.globals["pop_flash"] = pop_flash