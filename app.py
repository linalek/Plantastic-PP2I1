from flask import Flask

from back.back import back
from front.front import front

import secrets

app = Flask(__name__)
from utils.db_utils import *

app.register_blueprint(back)
app.register_blueprint(front)

app.secret_key = secrets.token_hex(16)

@app.route('/init_db')
def init_db():
    creation_db_plants()
    creation_db_users()
    creation_db_favorites()

    print(get_data())
    return "Database initialized"

@app.teardown_appcontext
def close_db(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

if __name__ == '__main__':
    app.run(debug=True)