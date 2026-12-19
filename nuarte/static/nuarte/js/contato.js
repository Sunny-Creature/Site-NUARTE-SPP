document.addEventListener("DOMContentLoaded", () => {
    const formulario = document.getElementById("form-contato");

    if (!formulario) {
        return;
    }

    formulario.addEventListener("submit", async (evento) => {
        evento.preventDefault();

        const botao = formulario.querySelector(
            'button[type="submit"], input[type="submit"]'
        );

        if (botao) {
            botao.disabled = true;
        }

        try {
            const resposta = await requisicaoAJAX(
                "/dashboard/ajax/contatos/criar/",
                {
                    method: "POST",
                    body: new FormData(formulario)
                }
            );

            alert(resposta.mensagem);
            formulario.reset();

        } catch (erro) {
            alert("Não foi possível enviar a mensagem: " + erro.message);

        } finally {
            if (botao) {
                botao.disabled = false;
            }
        }
    });
});