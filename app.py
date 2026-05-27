from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
DATABASE = 'flashcards.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(DATABASE):
        conn = get_db()
        conn.execute('''
            CREATE TABLE flashcards (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                subject TEXT,
                difficult BOOLEAN DEFAULT 0
            )
        ''')
        conn.commit()
        conn.close()

@app.route('/')
def index():
    db = get_db()
    # Get all flashcards
    flashcards = db.execute('SELECT * FROM flashcards ORDER BY id DESC').fetchall()
    # Separate difficult and normal
    difficult_cards = [card for card in flashcards if card['difficult']]
    normal_cards = [card for card in flashcards if not card['difficult']]
    db.close()
    return render_template('index.html', normal_cards=normal_cards, difficult_cards=difficult_cards)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        question = request.form['question']
        answer = request.form['answer']
        subject = request.form['subject']
        if not question or not answer:
            # In a real app, we'd flash an error, but for simplicity we'll just redirect back
            return redirect(url_for('add'))
        db = get_db()
        db.execute('INSERT INTO flashcards (question, answer, subject) VALUES (?, ?, ?)',
                   (question, answer, subject))
        db.commit()
        db.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    db = get_db()
    card = db.execute('SELECT * FROM flashcards WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        question = request.form['question']
        answer = request.form['answer']
        subject = request.form['subject']
        if not question or not answer:
            return redirect(url_for('edit', id=id))
        db.execute('UPDATE flashcards SET question = ?, answer = ?, subject = ? WHERE id = ?',
                   (question, answer, subject, id))
        db.commit()
        db.close()
        return redirect(url_for('index'))
    db.close()
    return render_template('edit.html', card=card)

@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    db = get_db()
    db.execute('DELETE FROM flashcards WHERE id = ?', (id,))
    db.commit()
    db.close()
    return redirect(url_for('index'))

@app.route('/mark_difficult/<int:id>', methods=['POST'])
def mark_difficult(id):
    db = get_db()
    card = db.execute('SELECT difficult FROM flashcards WHERE id = ?', (id,)).fetchone()
    new_difficult = 0 if card['difficult'] else 1
    db.execute('UPDATE flashcards SET difficult = ? WHERE id = ?', (new_difficult, id))
    db.commit()
    db.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)