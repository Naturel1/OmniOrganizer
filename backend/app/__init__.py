import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

env_path = Path().cwd() / ".env.local"
if os.path.exists(env_path):
    load_dotenv(env_path, override=True)

app = Flask("app")

db = SQLAlchemy(app)
migrate = Migrate(app, db)

