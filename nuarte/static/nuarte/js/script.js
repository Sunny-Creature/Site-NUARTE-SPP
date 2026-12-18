// - - - - PÁGINA PRINCIPAL - - - -
const contactForm = document.querySelector("#contactForm");
const feedback = document.querySelector("#formFeedback");

contactForm.addEventListener("submit", (event) => {
  event.preventDefault();

  feedback.textContent = "Mensagem enviada com sucesso! :-)";
  contactForm.reset();
});

const spinner = `
<div class="d-flex justify-content-center align-items-center" style="height: 200px;">
    <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Carregando...</span>
    </div>
</div>`