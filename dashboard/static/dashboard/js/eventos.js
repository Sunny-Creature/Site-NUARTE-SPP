const URL_EVENTOS = "/dashboard/ajax/eventos/";

async function listarEventos() {
    return await requisicaoAJAX(URL_EVENTOS);
}

async function novoEvento(formulario) {
    return await requisicaoAJAX(
        URL_EVENTOS + "criar/",
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}

async function editarEvento(id, formulario) {
    return await requisicaoAJAX(
        `${URL_EVENTOS}${id}/editar/`,
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}

async function removerEvento(id) {
    return await requisicaoAJAX(
        `${URL_EVENTOS}${id}/excluir/`,
        {
            method: "POST"
        }
    );
}