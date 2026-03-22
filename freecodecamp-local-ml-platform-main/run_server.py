import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Now import and run uvicorn
import uvicorn

if __name__ == "__main__":
    uvicorn.run("src.serve_naive:app", host="0.0.0.0", port=8000, reload=True)
