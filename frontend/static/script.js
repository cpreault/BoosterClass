
// Envoi du formulaire de contact
document.getElementById('contactForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    const content = document.getElementById('content').value;

    const response = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({ name, email, content })
    });

    if (response.ok) {
        alert('Message envoyé avec succès !');
        document.getElementById('contactForm').reset();
    } else {
        alert('Erreur lors de l\'envoi du message.');
    }
});

// Création d'un article
document.getElementById('articleForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const title = document.getElementById('title').value;
    const content = document.getElementById('content').value;
    const author = document.getElementById('author').value;

    
    const response = await fetch('/api/articles', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({ title, content, author })
    });

    if (response.ok) {
        alert('Article créé avec succès !');
        document.getElementById('articleForm').reset();
    } else {
        alert('Erreur lors de la création de l\'article.');
    }
});
