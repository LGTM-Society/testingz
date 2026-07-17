#!/usr/bin/env python3
"""
Test to verify that the .env file doesn't contain hardcoded sensitive credentials.
This test ensures the SAST finding has been properly addressed.
"""

import os
import re

def test_env_file_security():
    """Test that .env file doesn't contain hardcoded sensitive credentials."""
    
    # Patterns that indicate hardcoded sensitive data
    sensitive_patterns = [
        r'AKIA[0-9A-Z]{16}',  # AWS Access Key ID pattern
        r'sk_live_[0-9a-zA-Z]{24}',  # Stripe live secret key pattern
        r'ghp_[A-Za-z0-9]{36}',  # GitHub personal access token pattern
        r'SG\.[A-Za-z0-9_-]{22}\.[A-Za-z0-9_-]{43}',  # SendGrid API key pattern
        r'-----BEGIN RSA PRIVATE KEY-----',  # RSA private key pattern
    ]
    
    env_file_path = '.env'
    
    if not os.path.exists(env_file_path):
        print(f"❌ {env_file_path} file not found")
        return False
    
    with open(env_file_path, 'r') as f:
        content = f.read()
    
    # Check for sensitive patterns
    for pattern in sensitive_patterns:
        if re.search(pattern, content):
            print(f"❌ Found sensitive pattern in {env_file_path}: {pattern}")
            return False
    
    # Check that placeholder values are used
    expected_placeholders = [
        'your_aws_access_key_here',
        'your_aws_secret_access_key_here',
        'sk_test_your_stripe_test_key_here',
        'ghp_your_github_token_here'
    ]
    
    for placeholder in expected_placeholders:
        if placeholder not in content:
            print(f"❌ Expected placeholder not found: {placeholder}")
            return False
    
    print("✅ .env file security test passed - no hardcoded credentials found")
    return True

def test_gitignore_exists():
    """Test that .gitignore exists and contains appropriate entries."""
    
    if not os.path.exists('.gitignore'):
        print("❌ .gitignore file not found")
        return False
    
    with open('.gitignore', 'r') as f:
        content = f.read()
    
    required_entries = ['.env.local', '.env.production']
    
    for entry in required_entries:
        if entry not in content:
            print(f"❌ .gitignore missing required entry: {entry}")
            return False
    
    print("✅ .gitignore test passed - contains required entries")
    return True

def test_env_example_exists():
    """Test that .env.example exists as a template."""
    
    if not os.path.exists('.env.example'):
        print("❌ .env.example file not found")
        return False
    
    print("✅ .env.example test passed - template file exists")
    return True

if __name__ == '__main__':
    print("Running environment security tests...")
    
    tests = [
        test_env_file_security,
        test_gitignore_exists,
        test_env_example_exists
    ]
    
    all_passed = True
    for test in tests:
        if not test():
            all_passed = False
        print()
    
    if all_passed:
        print("🎉 All tests passed! SAST finding has been successfully addressed.")
        exit(0)
    else:
        print("❌ Some tests failed.")
        exit(1)
