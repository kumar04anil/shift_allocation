from sqlalchemy import text
from app.db.database import engine

def main():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT version()"))
            print("✅ Database Connected!")
            print(result.scalar())
    except Exception as e:
        print("❌ Database Connection Failed!")
        print(e)


if __name__ == "__main__":
    main()