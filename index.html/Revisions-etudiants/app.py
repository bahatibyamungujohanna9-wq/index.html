@app.route('/courses', methods=['POST'])
def add_course():
    data = request.get_json()
    user_id = data.get('user_id')
    subject = data.get('subject')
    title = data.get('title')
    raw_content = data.get('raw_content')

    if not (user_id and subject and title and raw_content):
        return jsonify({'error': 'Tous les champs sont requis'}), 400

    # Simulation de la génération de résumé et questions (à relier à une IA plus tard)
    summary = f"Résumé structuré de {title}: {raw_content[:100]}..."
    
    questions = [
        {
            "question": f"Quel est le point clé concernant {title} ?",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "correct_answer": "Option A"
        }
    ]
    
    tasks = [
        {"task_title": f"Révision 1: {title}", "due_date": "2026-12-10"},
        {"task_title": f"Révision 2: {title}", "due_date": "2026-12-14"}
    ]

    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute(
        'INSERT INTO courses (user_id, subject, title, raw_content, summary) VALUES (?, ?, ?, ?, ?)',
        (user_id, subject, title, raw_content, summary)
    )
    course_id = cur.lastrowid

    for q in questions:
        cur.execute(
            '''INSERT INTO flashcards_or_questions (course_id, question, options_json, correct_answer)
               VALUES (?, ?, ?, ?)''',
            (course_id, q['question'], json.dumps(q['options']), q['correct_answer'])
        )

    for t in tasks:
        cur.execute(
            '''INSERT INTO study_tasks (course_id, task_title, due_date)
               VALUES (?, ?, ?)''',
            (course_id, t['task_title'], t['due_date'])
        )

    conn.commit()
    conn.close()

    return jsonify({
        'course_id': course_id,
        'summary': summary,
        'questions': questions,
        'tasks': tasks
    }), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)