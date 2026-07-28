from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Create a list called 'events' with a couple of sample event dictionaries
events = [
    {"id": 1, "title": "Yoga in the Park"},
    {"id": 2, "title": "Lake 5K Run"}
]

# Route for "/"
@app.route("/", methods=["GET"])
def welcome():
    return jsonify({"message": "Welcome!"}), 200

# GET route for "/events"
@app.route("/events", methods=["GET"])
def get_events():
    return jsonify(events), 200

# POST route for "/events"
@app.route("/events", methods=["POST"])
def add_event():
    # Get JSON data from the request
    data = request.get_json()

    # Validate that "title" exists
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    # Generate a unique ID
    new_id = max((event["id"] for event in events), default=0) + 1

    # Create the new event
    new_event = {
        "id": new_id,
        "title": data["title"]
    }

    # Add it to the list
    events.append(new_event)

    # Return the new event
    return jsonify(new_event), 201


if __name__ == "__main__":
    app.run(debug=True)