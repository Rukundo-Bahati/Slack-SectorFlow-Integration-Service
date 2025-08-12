import os
from flask import Flask, request, jsonify, abort
from slack_sdk.signature import SignatureVerifier

# Ensure sensitive data is stored in environment variables
SLACK_SIGNING_SECRET = os.getenv('SLACK_SIGNING_SECRET')
sectorflow_api_key = os.getenv('SECTORFLOW_API_KEY')

# Slack signature verifier
signature_verifier = SignatureVerifier(SLACK_SIGNING_SECRET)

@app.route('/slack/events', methods=['POST'])
def handle_slack_event():
    if not signature_verifier.is_valid_request(request.get_data(), request.headers):
        abort(400, description="Invalid request signature")
    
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
