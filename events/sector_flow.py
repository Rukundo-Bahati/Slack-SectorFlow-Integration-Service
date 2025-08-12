def handle_some_event(data):
    try:
        response = requests.post(
            'https://api.sectorflow.com/event',
            headers={'Authorization': f'Bearer {sectorflow_api_key}'},
            json=data
        )
        response.raise_for_status()
        logging.info("Sectorflow event handled successfully: %s", data)
    except requests.RequestException as e:
        logging.error("Error handling Sectorflow event: %s", str(e))
