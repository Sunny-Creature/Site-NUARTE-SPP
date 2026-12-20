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

    const headers = {
        ...opcoes.headers,
    };

    if (csrfToken && opcoes.method && opcoes.method !== "GET") {
        headers["X-CSRFToken"] = csrfToken;
    }

    const resposta = await fetch(url, {
        ...opcoes,
        headers,
        credentials: "same-origin",
    });

    if (resposta.redirected && resposta.url.includes("/registro/login/")) {
        throw new Error("Sessão encerrada. Entre novamente no sistema.");
    }
    if (resposta.status === 403) {
        throw new Error("Acesso negado. Verifique suas permissões ou atualize a página.");
    }
    const tipo = resposta.headers.get("content-type") || "";

    if (!tipo.includes("application/json")) {
        throw new Error(
            "O servidor não retornou JSON. Verifique a autenticação, as permissões e a URL."
        );
    }

    const dados = await resposta.json();

    if (!resposta.ok) {
        const erros = dados.erros || dados.erro || dados.mensagem;

        throw new Error(
            typeof erros === "string"
                ? erros
                : erros && typeof erros === "object" ? Object.entries(erros).map(([campo, mensagens]) => campo + ": " + (Array.isArray(mensagens) ? mensagens.map(m => m.message || m).join(", ") : mensagens)).join("; ") : "Erro na requisição."
        );
    }

    return dados;
}