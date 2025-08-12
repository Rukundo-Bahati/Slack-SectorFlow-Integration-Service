import logging

logging.basicConfig(level=logging.INFO)

def handle_message_event(user, text, channel):
    slack_app = get_slack_app_by_channel(channel)
    if not slack_app:
        logging.error("No Slack app found for channel: %s", channel)
        return

    slack_client = WebClient(token=slack_app['slack_bot_token'])
    try:
        response = slack_client.chat_postMessage(
            channel=channel,
            text=f"Hello <@{user}>! You said: {text}"
        )
    except SlackApiError as e:
        logging.error("Error posting message: %s", e.response['error'])

@app.route('/install', methods=['POST'])
def install_app():
    try:
        data = request.json
        customer_name = data.get('customer_name')
        slack_team_id = data.get('slack_team_id')
        sectorflow_id = data.get('sectorflow_id')
        slack_bot_token = data.get('slack_bot_token')
        slack_signing_secret = data.get('slack_signing_secret')
        slack_app_id = data.get('slack_app_id')

        if not all([customer_name, slack_team_id, sectorflow_id, slack_bot_token, slack_signing_secret, slack_app_id]):
            abort(400, description="Missing parameters")

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO customers (name, slack_team_id, sectorflow_id)
            VALUES (?, ?, ?)
        ''', (customer_name, slack_team_id, sectorflow_id))
        customer_id = cursor.lastrowid

        cursor.execute('''
            INSERT INTO slack_apps (customer_id, slack_bot_token, slack_signing_secret, slack_app_id)
            VALUES (?, ?, ?, ?)
        ''', (customer_id, slack_bot_token, slack_signing_secret, slack_app_id))
        
        conn.commit()
        conn.close()

        logging.info("App installed for customer: %s", customer_name)
        return jsonify({'status': 'app installed'})
    except Exception as e:
        logging.error("Error installing app: %s", str(e))
        abort(500, description="Internal Server Error")

if __name__ == '__main__':
    app.run(port=5000)
