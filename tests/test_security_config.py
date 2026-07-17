import os
import subprocess
import tempfile
import unittest


class TestSecurityConfiguration(unittest.TestCase):
    """Test that security configurations are properly set up."""
    
    def test_gitignore_exists(self):
        """Test that .gitignore file exists."""
        gitignore_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.gitignore')
        self.assertTrue(os.path.exists(gitignore_path), ".gitignore file should exist")
    
    def test_gitignore_contains_env_rules(self):
        """Test that .gitignore contains rules to ignore .env files."""
        gitignore_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.gitignore')
        with open(gitignore_path, 'r') as f:
            content = f.read()
        
        self.assertIn('.env', content, ".gitignore should contain .env rule")
        self.assertIn('.env.local', content, ".gitignore should contain .env.local rule")
    
    def test_env_example_exists(self):
        """Test that .env.example file exists."""
        env_example_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env.example')
        self.assertTrue(os.path.exists(env_example_path), ".env.example file should exist")
    
    def test_env_example_contains_safe_values(self):
        """Test that .env.example contains only safe placeholder values."""
        env_example_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env.example')
        with open(env_example_path, 'r') as f:
            content = f.read()
        
        # Check that it contains placeholder text, not real secrets
        self.assertIn('your_aws_access_key_here', content)
        self.assertIn('your_aws_secret_key_here', content)
        self.assertIn('your_jwt_secret_here', content)
        
        # Ensure it doesn't contain real-looking secrets
        self.assertNotIn('AKIA', content)  # Real AWS keys start with AKIA
        self.assertNotIn('sk_live_', content)  # Real Stripe keys start with sk_live_
        self.assertNotIn('ghp_', content)  # Real GitHub tokens start with ghp_
    
    def test_env_file_is_ignored_by_git(self):
        """Test that .env files are properly ignored by git."""
        repo_root = os.path.dirname(os.path.dirname(__file__))
        
        # Create a temporary .env file
        env_path = os.path.join(repo_root, '.env')
        with open(env_path, 'w') as f:
            f.write('TEST_SECRET=should_not_be_tracked\n')
        
        try:
            # Check git status
            result = subprocess.run(
                ['git', 'status', '--porcelain', '.env'],
                cwd=repo_root,
                capture_output=True,
                text=True
            )
            
            # If .env is properly ignored, git status should return empty
            self.assertEqual(result.stdout.strip(), '', 
                           ".env file should be ignored by git")
        
        finally:
            # Clean up
            if os.path.exists(env_path):
                os.remove(env_path)


if __name__ == '__main__':
    unittest.main()
