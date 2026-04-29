#!/usr/bin/env python3
"""
Pack.py - GameZone Package Builder
This script copies latest game files and builds the .deb package.
"""

import os
import shutil
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.join(SCRIPT_DIR, "..", "project")
PACKAGE_DIR = os.path.join(SCRIPT_DIR, "gamezone_1.0.0_all")
OUTPUT_DEB = os.path.join(SCRIPT_DIR, "gamezone_1.0.0_all.deb")

GAME_FILES = ["index.html", "game.js", "game.css"]

def check_package_structure():
    """Check if packaging folder exists with required files."""
    print("Checking package structure...")
    
    required_dirs = [
        os.path.join(PACKAGE_DIR, "DEBIAN"),
        os.path.join(PACKAGE_DIR, "usr", "share", "gamezone"),
        os.path.join(PACKAGE_DIR, "usr", "share", "applications"),
        os.path.join(PACKAGE_DIR, "usr", "share", "icons", "hicolor", "16x16", "apps"),
        os.path.join(PACKAGE_DIR, "usr", "share", "icons", "hicolor", "256x256", "apps"),
    ]
    
    missing = []
    for d in required_dirs:
        if not os.path.exists(d):
            missing.append(d)
    
    if missing:
        print("ERROR: Missing directories:")
        for m in missing:
            print(f"  - {m}")
        return False
    
    print("OK: Package structure complete")
    return True

def copy_latest_files():
    """Copy latest game files from project directory."""
    print("\nCopying latest files from project/ ...")
    
    gamezone_dir = os.path.join(PACKAGE_DIR, "usr", "share", "gamezone")
    
    for filename in GAME_FILES:
        src = os.path.join(PROJECT_DIR, filename)
        dst = os.path.join(gamezone_dir, filename)
        
        if not os.path.exists(src):
            print(f"WARNING: {filename} not found in project/")
            continue
        
        shutil.copy2(src, dst)
        print(f"  Copied: {filename}")
    
    print("OK: Files copied successfully")

def build_package():
    """Build the .deb package."""
    print("\nBuilding .deb package...")
    
    if os.path.exists(OUTPUT_DEB):
        os.remove(OUTPUT_DEB)
        print(f"Removed old: {OUTPUT_DEB}")
    
    result = subprocess.run(
        ["dpkg-deb", "-b", PACKAGE_DIR, OUTPUT_DEB],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        size = os.path.getsize(OUTPUT_DEB)
        print(f"OK: Package created: {OUTPUT_DEB}")
        print(f"    Size: {size:,} bytes")
        return True
    else:
        print(f"ERROR: {result.stderr}")
        return False

def verify_package():
    """Verify the created package."""
    print("\nVerifying package...")
    
    result = subprocess.run(
        ["dpkg-deb", "-I", OUTPUT_DEB],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print(result.stdout)
        return True
    else:
        print(f"WARNING: {result.stderr}")
        return True

def main():
    print("=" * 50)
    print("GameZone Package Builder")
    print("=" * 50)
    
    if not check_package_structure():
        sys.exit(1)
    
    copy_latest_files()
    
    if not build_package():
        sys.exit(1)
    
    verify_package()
    
    print("\n" + "=" * 50)
    print("PACKAGING COMPLETE")
    print("=" * 50)
    print(f"Output: {OUTPUT_DEB}")

if __name__ == "__main__":
    main()