# testingz

## Environment Setup

This project uses environment variables for configuration. To set up your environment:

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit the `.env` file with your actual values:
   - Replace placeholder values with your real API keys and secrets
   - Never commit the `.env` file to version control
   - Keep your credentials secure and private

## Security Notice

- The `.env` file is ignored by git to prevent accidental commits of sensitive data
- Always use `.env.example` as a template for required environment variables
- Never share your actual `.env` file or commit it to the repository
