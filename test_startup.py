#!/usr/bin/env python
"""Quick test to verify application initialization without GUI."""

import sys
import time
import torch
import cv2
import mediapipe as mp
import numpy as np
from pathlib import Path

def test_imports():
    """Test that all required modules can be imported."""
    print("Testing imports...")
    try:
        import cv2
        print("✓ OpenCV imported successfully")
    except ImportError as e:
        print(f"✗ OpenCV import failed: {e}")
        return False
    
    try:
        import mediapipe
        print("✓ MediaPipe imported successfully")
    except ImportError as e:
        print(f"✗ MediaPipe import failed: {e}")
        return False
    
    try:
        import torch
        print(f"✓ PyTorch imported successfully (version: {torch.__version__})")
    except ImportError as e:
        print(f"✗ PyTorch import failed: {e}")
        return False
    
    try:
        from sklearn.model_selection import train_test_split
        print("✓ scikit-learn imported successfully")
    except ImportError as e:
        print(f"✗ scikit-learn import failed: {e}")
        return False
    
    try:
        from PIL import Image, ImageDraw, ImageFont
        print("✓ Pillow imported successfully")
    except ImportError as e:
        print(f"✗ Pillow import failed: {e}")
        return False
    
    try:
        from scipy import stats
        print("✓ SciPy imported successfully")
    except ImportError as e:
        print(f"✗ SciPy import failed: {e}")
        return False
    
    try:
        from tqdm import tqdm
        print("✓ tqdm imported successfully")
    except ImportError as e:
        print(f"✗ tqdm import failed: {e}")
        return False
    
    return True

def test_torch_device():
    """Test PyTorch device availability."""
    print("\nTesting PyTorch device...")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"✓ Using device: {device}")
    return True

def test_directories():
    """Test that required directories can be created."""
    print("\nTesting directory structure...")
    base_dir = Path(__file__).parent
    dirs = {
        "models": base_dir / "models",
        "output": base_dir / "output",
        "screenshots": base_dir / "output" / "screenshots",
        "recordings": base_dir / "output" / "recordings",
        "logs": base_dir / "output" / "logs",
    }
    
    for name, path in dirs.items():
        try:
            path.mkdir(parents=True, exist_ok=True)
            print(f"✓ {name} directory: {path}")
        except Exception as e:
            print(f"✗ Failed to create {name} directory: {e}")
            return False
    
    return True

def test_mediapipe_hands():
    """Test MediaPipe Hands initialization."""
    print("\nTesting MediaPipe Hands initialization...")
    try:
        mp_hands = mp.solutions.hands
        hands = mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.6,
        )
        print("✓ MediaPipe Hands initialized successfully")
        hands.close()
        return True
    except Exception as e:
        print(f"✗ MediaPipe Hands initialization failed: {e}")
        return False

def main():
    print("=" * 60)
    print("Sign Language Recognition - Startup Test")
    print("=" * 60)
    
    tests = [
        ("Imports", test_imports),
        ("PyTorch Device", test_torch_device),
        ("Directory Structure", test_directories),
        ("MediaPipe Hands", test_mediapipe_hands),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"✗ {test_name} test failed with exception: {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    all_passed = all(result for _, result in results)
    
    if all_passed:
        print("\n✓ All tests passed! Application should be ready to run.")
        print("\nTo start the application, run:")
        print("  python main.py")
        return 0
    else:
        print("\n✗ Some tests failed. Please fix the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
