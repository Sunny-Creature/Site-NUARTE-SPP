const URL_EVENTOS = "/dashboard/ajax/eventos/";

async function listarEventos() {
    try {
        const dados = await requisicaoAJAX(URL_EVENTOS);

        console.log("Eventos:", dados.eventos);
        return dados.eventos;

    } catch (erro) {
        console.error("Ocorreu um erro ao listar os eventos: ", erro);
        throw erro;
    }
}

async function novoEvento(formulario) {
    try {
        const dadosFormulario = new FormData(formulario);
        const resposta = await requisicaoAJAX(URL_EVENTOS + "novo/",
            {
                method: "POST",
                body: dadosFormulario
            }
        );
        
        console.log(resposta.mensagem);
        return resposta;
        
    } catch (erro) {
        console.error("Ocorreu um erro ao cadastrar o evento: ", erro);
        throw erro;
    }
}

// EDITAR EVENTO
async function editarEvento(id, formulario) {

    try {
        const dadosFormulario = new FormData(formulario);
        const resposta = await requisicaoAJAX(`${URL_EVENTOS}${id}/editar/`,
            {
                method: "POST",
                body: dadosFormulario
            }
        );

        console.log(resposta.mensagem);
        return resposta;

    } catch (erro) {
        console.error("Ocorreu um erro ao editar o evento: ", erro);
        throw erro;
    }
}

async function removerEvento(id) {
    try {
        const resposta = await requisicaoAJAX(`${URL_EVENTOS}${id}/remover/`,
            {
                method: "POST"
            }
        );

        console.log(resposta.mensagem);
        return resposta;

    } catch (erro) {
        console.error("Ocorreu um erro ao remover o evento:", erro);
        throw erro;
    }
}