# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from app.core.config import settings
from app.terminal.server import create_app

app = create_app(settings)
