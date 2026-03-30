#!/usr/bin/env python3
"""
Quick script to switch between CSE, DSAI, and ECE branches
"""
import shutil
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "inputs")

BRANCHES = {
    "cse": {
        "combined": "combined.csv",  # Already the default
        "elective": "elective.csv",
        "rooms": "rooms.csv",
    },
    "dsai": {
        "combined": "combined_dsai_jan_apr_2026.csv",
        "elective": "elective_dsai_jan_apr_2026.csv",
        "rooms": "rooms_dsai_jan_apr_2026.csv",
    },
    "ece": {
        "combined": "combined_ece_jan_apr_2026.csv",
        "elective": "elective_ece_jan_apr_2026.csv",
        "rooms": "rooms_ece_jan_apr_2026.csv",
    }
}

def switch_branch(branch_name):
    """Switch to specified branch"""
    branch_name = branch_name.lower().strip()
    
    if branch_name not in BRANCHES:
        print(f"ERROR: Invalid branch '{branch_name}'")
        print(f"Valid options: {', '.join(BRANCHES.keys())}")
        return False
    
    branch_files = BRANCHES[branch_name]
    
    try:
        # Copy files
        for file_type, source_file in branch_files.items():
            source_path = os.path.join(INPUT_DIR, source_file)
            
            if file_type == "combined":
                target_path = os.path.join(INPUT_DIR, "combined.csv")
            elif file_type == "elective":
                target_path = os.path.join(INPUT_DIR, "elective.csv")
            elif file_type == "rooms":
                target_path = os.path.join(INPUT_DIR, "rooms.csv")
            
            if not os.path.exists(source_path):
                print(f"ERROR: Source file not found: {source_file}")
                return False
            
            shutil.copy(source_path, target_path)
            print(f"   Copied {source_file} -> {os.path.basename(target_path)}")
        
        print(f"\nSUCCESS: Switched to {branch_name.upper()} branch")
        print(f"Now restart Flask: python app.py")
        print(f"Then refresh browser with Ctrl+F5")
        return True
    
    except Exception as e:
        print(f"ERROR: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python switch_branch.py [cse|dsai|ece]")
        print("\nExample:")
        print("  python switch_branch.py dsai   # Switch to DSAI")
        print("  python switch_branch.py ece    # Switch to ECE")
        sys.exit(1)
    
    branch = sys.argv[1]
    success = switch_branch(branch)
    sys.exit(0 if success else 1)
