from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os
from database import init_db


app = Flask(__name__)
DATABASE = 'chat.db'

# === ENCRYPTION FUNCTIONS ===

def generate_substitution_key(sentence):
    sentence = ''.join(filter(str.isalpha, sentence.lower()))
    seen = set()
    key = ''
    for char in sentence:
        if char not in seen:
            seen.add(char)
            key += char
    for char in 'abcdefghijklmnopqrstuvwxyz':
        if char not in seen:
            key += char
    return key

def substitution_encrypt(text, key):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    table = str.maketrans(alphabet, key)
    return text.lower().translate(table)

def substitution_decrypt(text, key):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    table = str.maketrans(key, alphabet)
    return text.lower().translate(table)

def full_encrypt(message, sentence):
    key = generate_substitution_key(sentence)
    return substitution_encrypt(message, key)

def full_decrypt(message, sentence):
    key = generate_substitution_key(sentence)
    return substitution_decrypt(message, key)

# === DATABASE ===

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(DATABASE):
        conn = get_db_connection()
        conn.execute('''
            CREATE TABLE messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender TEXT,
                message TEXT,
                decrypted TEXT
            )
        ''')
        conn.commit()
        conn.close()

# === ROUTES ===

@app.route('/', methods=['GET', 'POST'])
def chat():
    conn = get_db_connection()

    if request.method == 'POST':
        if 'clear' in request.form:
            conn.execute("DELETE FROM messages")
            conn.commit()
            conn.close()
            return redirect(url_for('chat'))

        name = request.form['name']
        message = request.form['message']
        key_sentence = request.form['custom_key']
        role = request.form['role']

        if role == 'Sender':
            encrypted = full_encrypt(message, key_sentence)
            conn.execute("INSERT INTO messages (sender, message, decrypted) VALUES (?, ?, ?)",
                         (name, encrypted, ''))
        elif role == 'Receiver':
            decrypted = full_decrypt(message, key_sentence)
            conn.execute("INSERT INTO messages (sender, message, decrypted) VALUES (?, ?, ?)",
                         (f"{name} (decrypted)", message, decrypted))

        conn.commit()

    messages = conn.execute("SELECT sender, message, decrypted FROM messages ORDER BY id DESC").fetchall()
    conn.close()
    return render_template('chat.html', messages=messages)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)

