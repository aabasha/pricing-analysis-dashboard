from database.connection import create_database_engine
from database.models import Base


def initialize_database():
    engine = create_database_engine()

    Base.metadata.create_all(engine)

    engine.dispose()


if __name__ == "__main__":
    initialize_database()
    print("Database tables created succefully")
