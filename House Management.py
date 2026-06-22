from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "house.db"


def get_db():

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    return conn


def init_db():

    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS houses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        owner_name TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


init_db()


# Add House
@app.route("/houses", methods=["POST"])
def add_house():

    data = request.get_json()

    if not data or not data.get("owner_name"):

        return jsonify({
            "error": "owner_name required"
        }), 400

    try:

        conn = get_db()

        conn.execute(
            """
            INSERT INTO houses(owner_name)
            VALUES(?)
            """,
            (data["owner_name"],)
        )

        conn.commit()

        conn.close()

        return jsonify({
            "message": "House added"
        }), 201

    except sqlite3.Error as e:

        return jsonify({
            "error": str(e)
        }), 500


# View Houses
@app.route("/houses", methods=["GET"])
def get_houses():

    try:

        conn = get_db()

        houses = conn.execute(
            "SELECT * FROM houses"
        ).fetchall()

        conn.close()

        return jsonify([
            dict(row)
            for row in houses
        ])

    except sqlite3.Error as e:

        return jsonify({
            "error": str(e)
        }), 500


# Delete House
@app.route("/houses/<int:id>", methods=["DELETE"])
def delete_house(id):

    try:

        conn = get_db()

        conn.execute(
            "DELETE FROM houses WHERE id=?",
            (id,)
        )

        conn.commit()

        conn.close()

        return jsonify({
            "message": "House deleted"
        })

    except sqlite3.Error as e:

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)