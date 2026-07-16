#!/usr/bin/env python3
"""
Test to verify that sensitive files are properly handled and not tracked in git.
"""

import os
import subprocess
import sys

def test_env_file_not_tracked():
    """Test that .env file is not tracked by git."""
    try:
        # Check if .env file is ignored by git
        result = subprocess.run(['git', 'check-ignore', '.env'], 
                              capture_output=True, text=True, cwd='/workspace')
        assert result.returncode == 0, ".env file should be ignored by git"
        assert '.env' in result.stdout, ".env file should be in git ignore output"
        print("✓ .env file is properly ignored by git")
    except Exception as e:
        print(f"✗ Error checking .env ignore status: {e}")
        return False
    return True

def test_env_file_not_in_git_ls_files():
    """Test that .env file is not in git tracked files."""
    try:
        result = subprocess.run(['git', 'ls-files'], 
                              capture_output=True, text=True, cwd='/workspace')
        tracked_files = result.stdout.split('\n')
        assert '.env' not in tracked_files, ".env file should not be tracked by git"
        print("✓ .env file is not in git tracked files")
    except Exception as e:
        print(f"✗ Error checking git tracked files: {e}")
        return False
    return True

def test_gitignore_exists():
    """Test that .gitignore file exists and contains .env."""
    try:
        gitignore_path = '/workspace/.gitignore'
        assert os.path.exists(gitignore_path), ".gitignore file should exist"
        
        with open(gitignore_path, 'r') as f:
            content = f.read()
        
        assert '.env' in content, ".gitignore should contain .env"
        print("✓ .gitignore file exists and contains .env")
    except Exception as e:
        print(f"✗ Error checking .gitignore: {e}")
        return False
    return True

def test_env_example_exists():
    """Test that .env.example file exists and is tracked."""
    try:
        env_example_path = '/workspace/.env.example'
        assert os.path.exists(env_example_path), ".env.example file should exist"
        
        result = subprocess.run(['git', 'ls-files'], 
                              capture_output=True, text=True, cwd='/workspace')
        tracked_files = result.stdout.split('\n')
        assert '.env.example' in tracked_files, ".env.example should be tracked by git"
        print("✓ .env.example file exists and is tracked by git")
    except Exception as e:
        print(f"✗ Error checking .env.example: {e}")
        return False
    return True

def test_no_sensitive_data_in_tracked_files():
    """Test that no AWS keys or other sensitive data is in tracked files."""
    try:
        result = subprocess.run(['git', 'ls-files'], 
                              capture_output=True, text=True, cwd='/workspace')
        tracked_files = [f.strip() for f in result.stdout.split('\n') if f.strip()]
        
        sensitive_patterns = ['AKIAI', 'sk_live_', 'ghp_']
        
        for file_path in tracked_files:
            if not file_path:
                continue
            full_path = os.path.join('/workspace', file_path)
            if os.path.isfile(full_path):
                try:
                    with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                    
                    for pattern in sensitive_patterns:
                        if pattern in content and file_path != '.env.example' and not file_path.startswith('tests/'):
                            print(f"✗ Found sensitive pattern '{pattern}' in tracked file: {file_path}")
                            return False
                except Exception:
                    # Skip binary files or files that can't be read
                    continue
        
        print("✓ No sensitive data found in tracked files")
    except Exception as e:
        print(f"✗ Error checking for sensitive data: {e}")
        return False
    return True

def main():
    """Run all security tests."""
    print("Running security tests...")
    print("=" * 50)
    
    tests = [
        test_env_file_not_tracked,
        test_env_file_not_in_git_ls_files,
        test_gitignore_exists,
        test_env_example_exists,
        test_no_sensitive_data_in_tracked_files
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All security tests passed! The SAST finding has been resolved.")
        return 0
    else:
        print("❌ Some security tests failed!")
        return 1

if __name__ == '__main__':
    sys.exit(main())
