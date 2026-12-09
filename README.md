# index.html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SaaS Révision - Générateur</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container">
        <h1>Générateur de Fiches & Planning</h1>
        <form id="courseForm">
            <input type="number" id="userId" placeholder="ID Utilisateur (ex: 1)" required>
            <input type="text" id="subject" placeholder="Matière (ex: Algèbre)" required>
            <input type="text" id="title" placeholder="Titre du chapitre" required>
            <textarea id="rawContent" placeholder="Collez votre cours ici..." rows="6" required></textarea>
            <button type="submit" id="generateBtn">Générer mes fiches et mon planning</button>
        </form>

        <div id="loading" class="hidden">Traitement en cours...</div>

        <div id="results" class="hidden">
            <h2>Résumé</h2>
            <div id="summaryOutput"></div>

            <h2>Quiz d'entraînement</h2>
            <div id="questionsOutput"></div>

            <h2>Planning de révision</h2>
            <ul id="tasksOutput"></ul>
        </div>
    </div>
    <script src="script.js"></script>
</body>
</html>
