"""
Script to create a downloadable package of the Smart Health Prediction System
This creates individual files that can be copied and saved manually
"""

import os
import shutil
from pathlib import Path

def create_download_instructions():
    """Create download instructions for the user"""
    
    instructions = """
# Smart Health Prediction System - Manual Download Instructions

Since the compressed file isn't accessible, here are the individual files you need to create the complete system:

## Step 1: Create Project Folder
Create a new folder called `health_prediction_system` on your computer.

## Step 2: Copy Files
Copy each of the following files into your project folder:

### Core Application Files:
"""
    
    # List all files in the health_prediction_system directory
    base_path = "health_prediction_system"
    
    if os.path.exists(base_path):
        for root, dirs, files in os.walk(base_path):
            for file in files:
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, base_path)
                instructions += f"- {rel_path}\n"
    
    instructions += """
## Step 3: File Contents
You can find the complete content of each file below. Create each file with exactly this content:

"""
    
    # Add file contents
    if os.path.exists(base_path):
        for root, dirs, files in os.walk(base_path):
            for file in files:
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, base_path)
                
                instructions += f"\n### File: {rel_path}\n"
                instructions += f"```{'python' if file.endswith('.py') else 'text'}\n"
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        instructions += content
                except Exception as e:
                    instructions += f"# Error reading file: {e}\n"
                
                instructions += "\n```\n"
    
    instructions += """
## Step 4: Run the Application
After creating all files:

1. Open command prompt/terminal in the project folder
2. Install dependencies: `pip install -r requirements.txt`
3. Run application: `streamlit run app.py --server.port 5000`
4. Open browser to: http://localhost:5000

## Quick Start Scripts
For easier setup, you can also create these startup scripts:

- Windows: Save the run.bat content as run.bat
- Linux/Mac: Save the run.sh content as run.sh and make it executable

"""
    
    return instructions

if __name__ == "__main__":
    instructions = create_download_instructions()
    
    with open("MANUAL_DOWNLOAD_GUIDE.md", "w", encoding="utf-8") as f:
        f.write(instructions)
    
    print("Manual download guide created: MANUAL_DOWNLOAD_GUIDE.md")
    print("This file contains all the code and instructions needed to recreate the system manually.")