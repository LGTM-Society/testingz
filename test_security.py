#!/usr/bin/env python3
"""
Test script to verify that sensitive data is not exposed in the repository.
"""
import os
import subprocess
import sys

def test_env_file_not_present():
    """Test that .env file is not present in the working directory."""
    assert not os.path.exists('.env'), ".env file should not be present in working directory"
    print("✓ .env file is not present in working directory")

def test_env_example_exists():
    """Test that .env.example file exists with safe placeholder values."""
    assert os.path.exists('.env.example'), ".env.example file should exist"
    
    with open('.env.example', 'r') as f:
        content = f.read()
    
    # Check that it contains placeholder text, not real credentials
    assert 'your_aws_access_key_here' in content, ".env.example should contain placeholder values"
    assert 'AKIAIOSFODNN7EXAMPLE' not in content, ".env.example should not contain real AWS keys"
    assert 'wJalrXUtnFEMI/K7MDENG' not in content, ".env.example should not contain real secrets"
    
    print("✓ .env.example exists with safe placeholder values")

def test_gitignore_exists():
    """Test that .gitignore file exists and includes .env."""
    assert os.path.exists('.gitignore'), ".gitignore file should exist"
    
    with open('.gitignore', 'r') as f:
        content = f.read()
    
    assert '.env' in content, ".gitignore should include .env"
    print("✓ .gitignore exists and includes .env")

def test_readme_has_security_instructions():
    """Test that README.md includes security setup instructions."""
    assert os.path.exists('README.md'), "README.md should exist"
    
    with open('README.md', 'r') as f:
        content = f.read()
    
    assert 'Environment Setup' in content, "README should include environment setup section"
    assert 'Security Notice' in content, "README should include security notice"
    assert '.env.example' in content, "README should mention .env.example"
    
    print("✓ README.md includes proper security instructions")

def main():
    """Run all security tests."""
    print("Running security tests...")
    
    try:
        test_env_file_not_present()
        test_env_example_exists()
        test_gitignore_exists()
        test_readme_has_security_instructions()
        
        print("\n🎉 All security tests passed!")
        print("The SAST security issue has been properly addressed.")
        return 0
        
    except AssertionError as e:
        print(f"\n❌ Security test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}")
        return 1

if __name__ == '__main__':
    sys.exit(main())
