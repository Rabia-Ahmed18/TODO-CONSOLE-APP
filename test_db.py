import sys
import os

# Change to the backend directory to load .env
os.chdir(os.path.join(os.getcwd(), 'backend'))

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

sys.path.insert(0, os.path.join(os.getcwd(), 'src'))

# Import all models to register them with SQLModel
from app.models import todo, tag, user, priority  # Import all models to register them

from app.database.database import engine
from app.models.user import User
from sqlmodel import select

def test_database():
    print("Testing database connection...")
    try:
        # Try to create a session and query the database
        from sqlmodel import Session
        with Session(engine) as session:
            # Try to count users
            statement = select(User)
            users = session.exec(statement).all()
            print(f"Number of users in database: {len(users)}")
            print("Database connection successful!")
            
    except Exception as e:
        print(f"Database error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_database()