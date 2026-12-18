// - - - - COORDENADORES - - - -
async function listarCoordenadores() {
    return await requisicaoAJAX("/dashboard/ajax/coordenadores/");
}
async function novoCoordenador(formulario) {
    return await requisicaoAJAX(
        "/dashboard/ajax/coordenadores/novo/",
        {
            method: "POST",
            body: new FormData(formulario)
       }
    );
}
async function editarCoordenador(id, formulario) {
    return await requisicaoAJAX(`/dashboard/ajax/coordenadores/${id}/editar/`,
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}
async function removerCoordenador(id) {
    return await requisicaoAJAX(`/dashboard/ajax/coordenadores/${id}/remover/`,
        {
            method: "POST"
        }
    );
}

// - - - - GRUPOS - - - -
async function listarGrupos() {
    return await requisicaoAJAX("/dashboard/ajax/grupos/");
}
async function novoGrupo(formulario) {
    return await requisicaoAJAX("/dashboard/ajax/grupos/novo/",
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}
async function editarGrupo(id, formulario) {
    return await requisicaoAJAX(`/dashboard/ajax/grupos/${id}/editar/`,
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}
async function removerGrupo(id) {
    return await requisicaoAJAX(`/dashboard/ajax/grupos/${id}/remover/`,
        {
            method: "POST"
        }
    );
}

// - - - - HISTÓRIA - - - -
async function editarHistoria(formulario) {
    return await requisicaoAJAX(`/dashboard/ajax/historia/editar/`,
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}

// - - - - USUÁRIOS - - - -
async function listarUsuarios() {
    return await requisicaoAJAX("/dashboard/ajax/usuarios/");
}
async function novoUsuario(formulario) {
    return await requisicaoAJAX("/dashboard/ajax/usuarios/novo/",
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}
async function editarUsuario(id, formulario) {
    return await requisicaoAJAX(`/dashboard/ajax/usuarios/${id}/editar/`,
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}
async function removerUsuario(id) {
    return await requisicaoAJAX(`/dashboard/ajax/usuarios/${id}/remover/`,
        {
            method: "POST"
        }
    );
}

// - - - - CONTATOS - - - -
async function listarContatos() {
    return await requisicaoAJAX("/dashboard/ajax/contatos/");
}
async function enviarContato(formulario) {
    return await requisicaoAJAX("/dashboard/ajax/contatos/novo/",
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}