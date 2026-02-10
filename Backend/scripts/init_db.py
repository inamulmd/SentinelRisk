from database.session import engine
from database.models import RawTransaction  # 👈 FORCE model import
from database.session import Base


def init_db():
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created")


if __name__ == "__main__":
    init_db()
