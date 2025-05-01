from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

from {{new_application}} import settings, handlers
from {{new_application}}.settings import SQLALCHEMY_DATABASE_STATEMENT_TIMEOUT


engine: Engine
if settings.SQLALCHEMY_DATABASE_URI:
    engine = create_engine(
        settings.SQLALCHEMY_DATABASE_URI,
        pool_pre_ping=True,
        connect_args={'options': f'-c statement_timeout={SQLALCHEMY_DATABASE_STATEMENT_TIMEOUT}'}
    )
