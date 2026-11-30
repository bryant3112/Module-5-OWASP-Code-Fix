from flask import Flask, jsonify
from flask_login import current_user, login_required

app = Flask(__name__)

@app.route('/account/<user_id>')
@login_required
def get_account(user_id):

    if str(current_user.id) != user_id:
        return jsonify({"error": "Access denied"}), 403

    return jsonify({
        "id": current_user.id,
        "username": current_user.username
    })