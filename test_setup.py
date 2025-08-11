#!/usr/bin/env python3
"""
Test script to verify the Kitchen Talk Recorder app setup
"""

import sys
import importlib

def test_imports():
    """Test if all required packages can be imported"""
    required_packages = [
        'streamlit',
        'pandas', 
        'requests',
        'google.generativeai',
        'google.protobuf'  # Changed from 'protobuf' to 'google.protobuf'
    ]
    
    print("Testing package imports...")
    failed_imports = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package}")
        except ImportError as e:
            print(f"❌ {package}: {e}")
            failed_imports.append(package)
    
    return failed_imports

def test_directories():
    """Test if required directories exist"""
    import os
    
    print("\nTesting directory structure...")
    required_dirs = ['data', 'data/recordings', 'utils']
    
    missing_dirs = []
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✅ {dir_path}")
        else:
            print(f"❌ {dir_path} (missing)")
            missing_dirs.append(dir_path)
    
    return missing_dirs

def main():
    """Run all tests"""
    print("🧪 Kitchen Talk Recorder - Setup Test")
    print("=" * 50)
    
    # Test imports
    failed_imports = test_imports()
    
    # Test directories
    missing_dirs = test_directories()
    
    # Summary
    print("\n" + "=" * 50)
    if not failed_imports and not missing_dirs:
        print("🎉 All tests passed! The app should work correctly.")
        print("\nTo run the app:")
        print("streamlit run app.py")
    else:
        print("⚠️  Some issues found:")
        if failed_imports:
            print(f"• Install missing packages: pip install {' '.join(failed_imports)}")
        if missing_dirs:
            print(f"• Create missing directories: {', '.join(missing_dirs)}")
    
    return len(failed_imports) + len(missing_dirs)

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
