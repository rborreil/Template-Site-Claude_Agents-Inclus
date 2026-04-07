/* ============================================
   Main JS — Interactions de base
   ============================================ */

(function () {
  'use strict';

  /* --- Menu mobile toggle --- */
  const navToggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.nav');

  if (navToggle && nav) {
    navToggle.addEventListener('click', () => {
      const isOpen = nav.classList.toggle('is-open');
      navToggle.setAttribute('aria-expanded', String(isOpen));
      navToggle.setAttribute('aria-label', isOpen ? 'Fermer le menu' : 'Ouvrir le menu');
    });

    // Ferme le menu au clic sur un lien
    nav.querySelectorAll('.nav__link').forEach((link) => {
      link.addEventListener('click', () => {
        nav.classList.remove('is-open');
        navToggle.setAttribute('aria-expanded', 'false');
        navToggle.setAttribute('aria-label', 'Ouvrir le menu');
      });
    });
  }

  /* --- Validation basique du formulaire --- */
  const form = document.querySelector('.form');

  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      clearErrors();

      const fields = [
        { el: form.querySelector('#name'), msg: 'Veuillez entrer votre nom.', test: (v) => v.trim() !== '' },
        { el: form.querySelector('#email'), msg: 'Veuillez entrer une adresse email valide.', test: (v) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v) },
        { el: form.querySelector('#message'), msg: 'Veuillez entrer un message.', test: (v) => v.trim() !== '' },
      ];

      let firstInvalid = null;

      fields.forEach(({ el, msg, test }) => {
        if (!test(el.value)) {
          showError(el, msg);
          if (!firstInvalid) firstInvalid = el;
        }
      });

      if (firstInvalid) {
        firstInvalid.focus();
        return;
      }

      // Remplacer par un vrai envoi (API, emailjs, etc.)
      form.reset();
      showSuccess('Message envoyé avec succès !');
    });
  }

  function clearErrors() {
    form.querySelectorAll('.form__error').forEach((el) => el.remove());
    form.querySelectorAll('.form__input--error, .form__textarea--error').forEach((el) => {
      el.classList.remove('form__input--error', 'form__textarea--error');
    });
  }

  function showError(field, message) {
    const errorClass = field.tagName === 'TEXTAREA' ? 'form__textarea--error' : 'form__input--error';
    field.classList.add(errorClass);

    const error = document.createElement('span');
    error.className = 'form__error';
    error.setAttribute('role', 'alert');
    error.textContent = message;
    field.parentNode.appendChild(error);
  }

  function showSuccess(message) {
    const existing = form.querySelector('.form__success');
    if (existing) existing.remove();

    const success = document.createElement('p');
    success.className = 'form__success';
    success.setAttribute('role', 'status');
    success.textContent = message;
    form.appendChild(success);

    setTimeout(() => success.remove(), 4000);
  }
})();
