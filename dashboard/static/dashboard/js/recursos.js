// COORDENADORES
async function listarCoordenadores() {
    return await requisicaoAJAX("/dashboard/ajax/coordenadores/");
}
async function criarCoordenador(formulario) {
    return await requisicaoAJAX(
        "/dashboard/ajax/coordenadores/criar/",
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
async function excluirCoordenador(id) {
    return await requisicaoAJAX(`/dashboard/ajax/coordenadores/${id}/excluir/`,
        {
            method: "POST"
        }
    );
}

// GRUPOS
async function listarGrupos() {
    return await requisicaoAJAX("/dashboard/ajax/grupos/");
}
async function criarGrupo(formulario) {
    return await requisicaoAJAX("/dashboard/ajax/grupos/criar/",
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
async function excluirGrupo(id) {
    return await requisicaoAJAX(`/dashboard/ajax/grupos/${id}/excluir/`,
        {
            method: "POST"
        }
    );
}

// HISTÓRIA
async function listarHistorias() {
    return await requisicaoAJAX("/dashboard/ajax/historias/");
}
async function criarHistoria(formulario) {
    return await requisicaoAJAX("/dashboard/ajax/historias/criar/",
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}
async function editarHistoria(id, formulario) {
    return await requisicaoAJAX(`/dashboard/ajax/historias/${id}/editar/`,
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}
async function excluirHistoria(id) {
    return await requisicaoAJAX(`/dashboard/ajax/historias/${id}/excluir/`,
        {
            method: "POST"
        }
    );
}

// USUÁRIOS
async function listarUsuarios() {
    return await requisicaoAJAX("/dashboard/ajax/usuarios/");
}
async function criarUsuario(formulario) {
    return await requisicaoAJAX("/dashboard/ajax/usuarios/criar/",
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
async function excluirUsuario(id) {
    return await requisicaoAJAX(`/dashboard/ajax/usuarios/${id}/excluir/`,
        {
            method: "POST"
        }
    );
}

// CONTATOS
async function listarContatos() {
    return await requisicaoAJAX("/dashboard/ajax/contatos/");
}
async function enviarContato(formulario) {
    return await requisicaoAJAX("/dashboard/ajax/contatos/criar/",
        {
            method: "POST",
            body: new FormData(formulario)
        }
    );
}