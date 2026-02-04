import sys
import os

# Change to the backend directory to load .env
os.chdir(os.path.join(os.getcwd(), 'backend'))

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

sys.path.insert(0, os.path.join(os.getcwd(), 'src'))

# Import all models to register them with SQLModel
from app.models import todo, tag, user, priority

from app.database.database import engine
from app.services.user_service import create_user
from sqlmodel import Session

def test_user_creation():
    print("Testing user creation...")
    try:
        # Try to create a session and create a user
        with Session(engine) as session:
            # Try to create a test user
            test_user = create_user(session, "test@example.com", "testpassword")
            print(f"Created test user with ID: {test_user.id}")
            print("User creation successful!")
            
    except Exception as e:
        print(f"User creation error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_user_creation()