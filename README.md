# Slack & SectorFlow Integration Service

A Flask-based integration service that connects Slack workspaces with SectorFlow AI capabilities, enabling seamless communication between Slack channels and SectorFlow's AI services.

## 🚀 Features

- **Real-time Slack Integration**: Handle Slack events and messages with proper signature verification
- **SectorFlow AI Integration**: Forward events to SectorFlow's API for AI processing
- **App Installation Management**: RESTful API for installing and configuring apps
- **Database Persistence**: SQLite database for storing customer and app configurations
- **Security**: Request signature verification for Slack events
- **Error Handling**: Comprehensive logging and error management

## 📋 Prerequisites

- Python 3.8 or higher
- Slack workspace with admin permissions
- SectorFlow API credentials
- SQLite (included with Python)

## 🔧 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Rukundo-Bahati/Slack-SectorFlow-Integration-Service.git
cd Slack-SectorFlow-Integration-Service
```

### 2. Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
Create a `.env` file in the project root:
```env
# Slack Configuration
SLACK_SIGNING_SECRET=your_slack_signing_secret_here
SLACK_BOT_TOKEN=xoxb-your-bot-token-here

# SectorFlow Configuration
SECTORFLOW_API_KEY=your_sectorflow_api_key_here

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
```

### 5. Database Setup
The database will be automatically initialized when you first run the application. The SQLite database (`database.db`) will be created in the project root.

## 🏃‍♂️ Running the Application

### Development Mode
```bash
# Run the Flask development server
python app.py

# The service will start on http://localhost:5000
```

### Production Deployment
```bash
# Using Gunicorn
gunicorn app:app -b 0.0.0.0:5000 --workers=4

# Using Docker
docker build -t slack-sectorflow .
docker run -p 5000:5000 --env-file .env slack-sectorflow
```

## 🔗 API Endpoints

### Slack Integration
- `POST /slack/events` - Handle Slack events and interactions
  - Verifies request signatures
  - Handles URL verification challenges
  - Processes message events

### SectorFlow Integration
- `POST /sectorflow/events` - Receive events from SectorFlow
- Forwards events to SectorFlow API with proper authentication

### App Management
- `POST /install` - Install a new app configuration
  - **Required JSON payload**:
    ```json
    {
      "customer_name": "Your Company Name",
      "slack_team_id": "T1234567890",
      "sectorflow_id": "sf-123456",
      "slack_bot_token": "xoxb-your-bot-token",
      "slack_signing_secret": "your-signing-secret",
      "slack_app_id": "A1234567890"
    }
    ```

## 🛠️ Development

### Project Structure
```
slack-sectorflow-integration/
├── app.py                 # Main Flask application
├── db/
│   └── db.py             # Database initialization and models
├── events/
│   ├── error.py          # Error handling utilities
│   ├── install_app.py    # App installation handlers
│   └── sector_flow.py    # SectorFlow integration logic
├── database.db           # SQLite database (auto-created)
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables template
└── README.md           # This file
```

### Database Schema
The application uses two main tables:

**customers**
- `id` (INTEGER PRIMARY KEY)
- `name` (TEXT) - Customer/company name
- `slack_team_id` (TEXT) - Slack workspace identifier
- `sectorflow_id` (TEXT) - SectorFlow account identifier

**slack_apps**
- `id` (INTEGER PRIMARY KEY)
- `customer_id` (INTEGER) - Foreign key to customers
- `slack_bot_token` (TEXT) - Bot token for API access
- `slack_signing_secret` (TEXT) - For request verification
- `slack_app_id` (TEXT) - Slack app identifier

### Adding New Features
1. Create new handlers in appropriate `events/` files
2. Add new routes to `app.py`
3. Update database schema in `db/db.py` if needed
4. Add comprehensive logging for debugging

## 🔍 Slack App Configuration

1. Go to [Slack API Apps](https://api.slack.com/apps)
2. Create a new app or select existing one
3. Configure the following:

### OAuth & Permissions
Add these bot token scopes:
- `chat:write` - Send messages as bot
- `channels:history` - Read channel messages
- `groups:history` - Read private channel messages
- `im:history` - Read direct messages
- `mpim:history` - Read multi-party messages

### Event Subscriptions
- Enable events and set request URL to: `https://your-domain.com/slack/events`
- Subscribe to these bot events:
  - `message.channels`
  - `message.groups`
  - `message.im`
  - `message.mpim`

### Basic Information
- Note your:
  - Signing Secret (for `SLACK_SIGNING_SECRET`)
  - Bot User OAuth Token (for `SLACK_BOT_TOKEN`)

## 🧪 Testing

### Manual Testing
```bash
# Test health check
curl http://localhost:5000/

# Test app installation
curl -X POST http://localhost:5000/install \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "Test Company",
    "slack_team_id": "T1234567890",
    "sectorflow_id": "sf-123456",
    "slack_bot_token": "xoxb-test-token",
    "slack_signing_secret": "test-secret",
    "slack_app_id": "A1234567890"
  }'
```

### Using ngrok for Local Development
```bash
# Install ngrok
npm install -g ngrok

# Expose local server
ngrok http 5000

# Use the https URL for Slack event subscriptions
```

## 🔍 Troubleshooting

### Common Issues

**Database Connection Errors**
- Ensure `database.db` has write permissions
- Check if SQLite is properly installed

**Slack Signature Verification Failed**
- Verify `SLACK_SIGNING_SECRET` is correct
- Ensure no extra whitespace in environment variable

**SectorFlow API Errors**
- Check `SECTORFLOW_API_KEY` is valid
- Verify network connectivity to SectorFlow API

**Port Already in Use**
```bash
# Find process using port 5000
lsof -i :5000  # macOS/Linux
netstat -ano | findstr :5000  # Windows

# Kill process or use different port
python app.py --port 5001
```

## 📊 Monitoring

The application includes comprehensive logging:
- All requests are logged with timestamps
- Errors include full stack traces
- Database operations are logged
- External API calls are tracked

View logs in the console or configure logging to file:
```python
# Add to app.py for file logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support, please:
1. Check the troubleshooting section above
2. Review the logs for error messages
3. Open an issue on GitHub with detailed information
4. Contact the development team at support@your-org.com
