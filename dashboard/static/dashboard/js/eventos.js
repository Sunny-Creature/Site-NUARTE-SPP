const URL_EVENTOS = "/dashboard/ajax/eventos/";

// LISTAR EVENTOS
async function listarEventos() {
    try {
        const dados = await requisicaoAJAX(
            URL_EVENTOS
        );

        console.log("Eventos:", dados.eventos);
        return dados.eventos;

    } catch (erro) {
        console.error("Erro ao listar eventos:", erro);
        throw erro;
    }
}

// CADASTRAR EVENTO
async function cadastrarEvento(formulario) {
    try {
        const dadosFormulario = new FormData(formulario);
        const resposta = await requisicaoAJAX(
            URL_EVENTOS + "criar/",
            {
                method: "POST",
                body: dadosFormulario
            }
        );
        
        console.log(resposta.mensagem);
        return resposta;
        
    } catch (erro) {
        console.error("Erro ao cadastrar evento:", erro);
        throw erro;
    }
}

// EDITAR EVENTO
async function editarEvento(id, formulario) {

    try {
        const dadosFormulario = new FormData(formulario);
        const resposta = await requisicaoAJAX(
            `${URL_EVENTOS}${id}/editar/`,
            {
                method: "POST",
                body: dadosFormulario
            }
        );

        console.log(resposta.mensagem);
        return resposta;

    } catch (erro) {
        console.error("Erro ao editar evento:", erro);
        throw erro;
    }
}


// EXCLUIR EVENTO
async function excluirEvento(id) {

    try {
        const resposta = await requisicaoAJAX(
            `${URL_EVENTOS}${id}/excluir/`,
            {
                method: "POST"
            }
        );

        console.log(resposta.mensagem);
        return resposta;

    } catch (erro) {
        console.error("Erro ao excluir evento:", erro);
        throw erro;
    }
}