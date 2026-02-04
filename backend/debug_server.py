import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("Current working directory:", os.getcwd())
print("Python path:", sys.path[:3])  # Show first 3 entries

try:
    # Import the app using absolute import
    from app.main import app
    print("Successfully imported app")
    
    import uvicorn
    print("Successfully imported uvicorn")
    
    print("Starting server...")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False, log_level="info")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()