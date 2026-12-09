document.getElementById('courseForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const userId = document.getElementById('userId').value;
    const subject = document.getElementById('subject').value;
    const title = document.getElementById('title').value;
    const rawContent = document.getElementById('rawContent').value;

    const generateBtn = document.getElementById('generateBtn');
    const loading = document.getElementById('loading');
    const results = document.getElementById('results');

    generateBtn.disabled = true;
    loading.classList.remove('hidden');
    results.classList.add('hidden');

    try {
        const response = await fetch('/courses', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ user_id: userId, subject, title, raw_content: rawContent })
        });

        if (!response.ok) throw new Error('Erreur lors de la génération');

        const data = await response.json();

        // Affichage du résumé
        document.getElementById('summaryOutput').innerText = data.summary;

        // Affichage des questions
        const questionsContainer = document.getElementById('questionsOutput');
        questionsContainer.innerHTML = '';
        data.questions.forEach((q, index) => {
            questionsContainer.innerHTML += `
                <div class="question-block">
                    <p><strong>${index + 1}. ${q.question}</strong></p>
                    <ul>
                        ${q.options.map(opt => `<li>${opt}</li>`).join('')}
                    </ul>
                </div>
            `;
        });

        // Affichage des tâches
        const tasksContainer = document.getElementById('tasksOutput');
        tasksContainer.innerHTML = '';
        data.tasks.forEach(t => {
            tasksContainer.innerHTML += `<li>${t.task_title} (Date : ${t.due_date})</li>`;
        });

        results.classList.remove('hidden');
    } catch (error) {
        alert(error.message);
    } finally {
        generateBtn.disabled = false;
        loading.classList.add('hidden');
    }
});