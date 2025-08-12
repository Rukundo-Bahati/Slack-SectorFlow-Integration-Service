from flask import Flask, request, jsonify, abort
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
import requests
import sqlite3
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/slack/events', methods=['POST'])
def handle_slack_event():
    data = request.json
    if 'challenge' in data:
        return jsonify({'challenge': data['challenge']})
    
    if 'event' in data:
        event = data['event']
        if event['type'] == 'message':
            user = event['user']
            text = event['text']
            channel = event['channel']
            handle_message_event(user, text, channel)
    
    return jsonify({'status': 'received'})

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

@app.route('/sectorflow/events', methods=['POST'])
def handle_sectorflow_event():
    data = request.json
    event_type = data.get('event_type')
    if event_type == 'some_event':
        handle_some_event(data)
    return jsonify({'status': 'received'})

def handle_some_event(data):
    logging.info("Handling Sectorflow event: %s", data)

@app.route('/install', methods=['POST'])
def install_app():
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
    
    return jsonify({'status': 'app installed'})

def get_slack_app_by_channel(channel):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT slack_apps.* FROM slack_apps
        JOIN customers ON slack_apps.customer_id = customers.id
        WHERE customers.slack_team_id = ?
    ''', (channel,))
    app = cursor.fetchone()
    conn.close()
    return app

if __name__ == '__main__':
    app.run(port=5000)
