"""
Shared Flask extension instances.

Kept in their own module (rather than inside app.py) so that models,
schemas, and routes can all import `db` without triggering a circular
import with the application factory in app.py.
"""

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()
