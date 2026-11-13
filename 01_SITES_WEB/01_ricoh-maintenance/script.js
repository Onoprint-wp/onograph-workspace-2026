// Outil interactif de pré-diagnostic des pannes Ricoh
const diagnostics = {
  sc: {
    title: "Code Erreur Système (ex: SC 542, SC 551, SC 300)",
    cause: "Problème d'unité de fusion (four), thermistance ou laser.",
    solution: "⚠️ N'essayez pas de forcer le redémarrage en boucle. Il s'agit souvent d'une sécurité thermique ou d'un capteur encrassé. Une intervention technique d'Ulrich avec réinitialisation logicielle sécurisée est nécessaire.",
    actionText: "Demander le reset / réparation du code SC",
    urgence: "Élevée (Machine bloquée)"
  },
  jam: {
    title: "Bourrage Papier Répétitif",
    cause: "Rouleaux d'entraînement (pick-up rollers) lisses, poussière de papier ou patins usés.",
    solution: "Si le papier se bloque au même endroit à chaque feuille, les patins en caoutchouc doivent être nettoyés ou remplacés. Pièces disponibles immédiatement.",
    actionText: "Commander des rouleaux / Dépannage",
    urgence: "Moyenne"
  },
  streak: {
    title: "Traces, Lignes ou Bandes Noires",
    cause: "Tambour (drum) rayé, racle de nettoyage usée ou rouleau de charge encrassé.",
    solution: "Le remplacement de la racle ou du tambour redonne instantanément une qualité d'impression parfaite à 100%.",
    actionText: "Demander un devis Tambour / Racle",
    urgence: "Moyenne (Qualité dégradée)"
  },
  toner: {
    title: "Toner non reconnu ou impressions pâles",
    cause: "Puce de cartouche non détectée, développeur usé ou pompe à toner obstruée.",
    solution: "Nous fournissons des toners certifiés Ricoh avec puces neuves testées et réapprovisionnons le réservoir de développeur si nécessaire.",
    actionText: "Commander du Toner d'origine",
    urgence: "Faible à Moyenne"
  }
};

function selectDiagnostic(type) {
  const resultBox = document.getElementById('diagnostic-result');
  const data = diagnostics[type];
  
  if (!data) return;

  resultBox.innerHTML = `
    <div style="text-align: left; width: 100%;">
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
        <h3 style="color: var(--primary-red); font-size: 1.1rem; margin: 0;">${data.title}</h3>
        <span style="background: #FEE2E2; color: #B91C1C; font-size: 0.75rem; font-weight: 700; padding: 3px 8px; border-radius: 4px;">
          Urgence : ${data.urgence}
        </span>
      </div>
      <p style="margin-bottom: 6px; font-size: 0.9rem;"><strong>Cause probable :</strong> ${data.cause}</p>
      <p style="margin-bottom: 12px; font-size: 0.9rem; color: #334155;"><strong>Conseil d'Ulrich :</strong> ${data.solution}</p>
      <a href="https://wa.me/237600000000?text=Bonjour%20UlriTech,%20j%27ai%20un%20problème%20de%20type%20:%20${encodeURIComponent(data.title)}" 
         target="_blank"
         style="display: inline-block; background: #25D366; color: white; padding: 8px 14px; border-radius: 6px; text-decoration: none; font-weight: 600; font-size: 0.85rem;">
        💬 Demander conseil sur WhatsApp pour ce problème
      </a>
    </div>
  `;
  resultBox.style.background = "#FFFFFF";
  resultBox.style.border = "2px solid var(--primary-red)";
}

// Gestion de la soumission du formulaire express
function handleFormSubmit(event) {
  event.preventDefault();
  
  const name = document.getElementById('name').value;
  const phone = document.getElementById('phone').value;
  const model = document.getElementById('model').value;
  const service = document.getElementById('service-type').value;
  const message = document.getElementById('message').value;

  const feedback = document.getElementById('form-feedback');
  feedback.style.display = 'block';
  feedback.style.background = '#DCFCE7';
  feedback.style.color = '#15803D';
  feedback.style.border = '1px solid #86EFAC';
  feedback.innerHTML = `
    <strong>✅ Demande enregistrée avec succès !</strong><br>
    Merci ${name}. Ulrich prépare la fiche d'intervention pour votre copieur (${model || 'Modèle non spécifié'}) et vous contacte au <strong>${phone}</strong> sous 15 minutes.
  `;

  // Préparation du lien WhatsApp pré-rempli pour envoi direct optionnel
  const whatsappUrl = `https://wa.me/237600000000?text=Bonjour%20UlriTech,%20je%20suis%20${encodeURIComponent(name)}%20(${encodeURIComponent(phone)}).%20Besoin%20:%20${encodeURIComponent(service)}.%20Machine%20:%20${encodeURIComponent(model)}.%20Détail%20:%20${encodeURIComponent(message)}`;
  
  setTimeout(() => {
    feedback.innerHTML += `<br><a href="${whatsappUrl}" target="_blank" style="color: #15803D; font-weight: 700; text-decoration: underline; display: inline-block; margin-top: 6px;">👉 Cliquez ici pour envoyer aussi votre message sur WhatsApp</a>`;
  }, 1000);

  document.getElementById('booking-form').reset();
}
