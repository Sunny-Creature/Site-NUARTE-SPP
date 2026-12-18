function obterCSRFToken() {
    const cookies = document.cookie.split(";");

    for (let cookie of cookies) {
        cookie = cookie.trim();

        if (cookie.startsWith("csrftoken=")) {
            return decodeURIComponent(
                cookie.substring("csrftoken=".length)
            );
        }
    }
    return null;
}

async function requisicaoAJAX(url, opcoes = {}) {
    const csrfToken = obterCSRFToken();
    const resposta = await fetch(url, {
        ...opcoes,

        headers: {
            ...opcoes.headers,
            "X-CSRFToken": csrfToken,
        },

        credentials: "same-origin",
    });

    const dados = await resposta.json();

    if (!resposta.ok) {
        throw new Error(
            JSON.stringify(dados.erros || dados.mensagem || dados.erro)
        );
    }
    return dados;
}