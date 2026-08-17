#!/usr/bin/env python
"""
MediaPipe Compatibility Fix Script
Helps resolve the MediaPipe API compatibility issue.
"""

import subprocess
import sys
import os

def check_python_version():
    """Check Python version."""
    version_info = sys.version_info
    print(f"Current Python: {version_info.major}.{version_info.minor}.{version_info.micro}")
    return version_info

def recommend_solutions():
    """Provide recommended solutions."""
    print("\n" + "="*70)
    print("SOLUTION OPTIONS FOR MEDIAPIPE COMPATIBILITY")
    print("="*70)
    
    solutions = [
        {
            "name": "Option 1: Create Python 3.10/3.11 Virtual Environment",
            "steps": [
                "1. Install Python 3.10 or 3.11 from python.org",
                "2. Create a new venv: python3.10 -m venv .venv_py310",
                "3. Activate and reinstall dependencies",
                "4. Run: python main.py",
                "Pros: Simple, guaranteed to work",
                "Cons: Requires separate Python installation"
            ]
        },
        {
            "name": "Option 2: Use MediaPipe via conda-forge",
            "steps": [
                "1. Install Anaconda/Miniconda",
                "2. Create environment: conda create -n sign-lang python=3.10",
                "3. Activate: conda activate sign-lang",
                "4. Install: conda install -c conda-forge mediapipe",
                "Pros: conda-forge has older MediaPipe versions",
                "Cons: Requires conda/Anaconda"
            ]
        },
        {
            "name": "Option 3: Use Pre-built MediaPipe Wheel from Archive",
            "steps": [
                "1. Visit: https://github.com/google/mediapipe/releases",
                "2. Find MediaPipe 0.8.x or 0.9.x Python wheel for your Python version",
                "3. Download the .whl file",
                "4. Run: pip install /path/to/mediapipe-0.x.x-py3-none-win_amd64.whl",
                "Pros: Works with current Python",
                "Cons: Older versions may not support Python 3.13"
            ]
        },
    ]
    
    for i, solution in enumerate(solutions, 1):
        print(f"\n{solution['name']}")
        print("-" * 70)
        for step in solution['steps']:
            print(f"  {step}")
    
    print("\n" + "="*70)
    print("RECOMMENDED: Option 1 (Python 3.10/3.11)")
    print("="*70)
    print("""
The most reliable solution is to create a new virtual environment with 
Python 3.10 or 3.11 where MediaPipe wheels are readily available.

Quick Steps:
1. Download Python 3.10 from https://python.org
2. Run:
   python3.10 -m venv .venv_py310_fix
   .venv_py310_fix\\Scripts\\activate
   pip install --upgrade pip
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
   pip install opencv-python mediapipe numpy scikit-learn scipy tqdm matplotlib pillow
3. Run the application:
   python main.py
    """)

def main():
    print("="*70)
    print("MediaPipe Compatibility Fix Helper")
    print("="*70)
    
    version_info = check_python_version()
    
    print(f"\nPython {version_info.major}.{version_info.minor} detected")
    
    if version_info.major == 3 and version_info.minor >= 13:
        print("⚠️  Python 3.13 detected - MediaPipe compatibility issues found!")
        print("\nThe application requires MediaPipe's 'solutions' API which was")
        print("removed in MediaPipe 0.10.0. This version requires Python 3.10/3.11.")
    else:
        print("✓ Python version appears compatible")
    
    recommend_solutions()
    
    print("\n" + "="*70)
    print("For more information:")
    print("- MediaPipe Documentation: https://developers.google.com/mediapipe")
    print("- Project README: See README.md in the project directory")
    print("="*70)

if __name__ == "__main__":
    main()
