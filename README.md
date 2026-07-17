# testingz

## Environment Setup

This project requires environment variables to be configured. Follow these steps:

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and replace the placeholder values with your actual credentials:
   - `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`: Your AWS credentials
   - `DATABASE_URL`: Your database connection string
   - `STRIPE_SECRET_KEY`: Your Stripe API key
   - `GITHUB_TOKEN`: Your GitHub personal access token
   - `SENDGRID_API_KEY`: Your SendGrid API key
   - `SLACK_WEBHOOK_URL`: Your Slack webhook URL
   - `JWT_SECRET`: A secure random string for JWT signing
   - `PRIVATE_KEY`: Your RSA private key

**Important**: Never commit the `.env` file to version control as it contains sensitive information.
