// - - - - COORDENADORES - - - -

async function listarCoordenadores() {
    return requisicaoAJAX("/dashboard/ajax/coordenadores/");
}

async function novoCoordenador(formulario) {
    return requisicaoAJAX("/dashboard/ajax/coordenadores/criar/", {
        method: "POST",
        body: new FormData(formulario)
    });
}

async function editarCoordenador(id, formulario) {
    return requisicaoAJAX(`/dashboard/ajax/coordenadores/${id}/editar/`, {
        method: "POST",
        body: new FormData(formulario)
    });
}

async function removerCoordenador(id) {
    return requisicaoAJAX(`/dashboard/ajax/coordenadores/${id}/excluir/`, {
        method: "POST"
    });
}

// - - - - GRUPOS - - - -

async function listarGrupos() {
    return requisicaoAJAX("/dashboard/ajax/grupos/");
}

async function novoGrupo(formulario) {
    return requisicaoAJAX("/dashboard/ajax/grupos/criar/", {
        method: "POST",
        body: new FormData(formulario)
    });
}

async function editarGrupo(id, formulario) {
    return requisicaoAJAX(`/dashboard/ajax/grupos/${id}/editar/`, {
        method: "POST",
        body: new FormData(formulario)
    });
}

async function removerGrupo(id) {
    return requisicaoAJAX(`/dashboard/ajax/grupos/${id}/excluir/`, {
        method: "POST"
    });
}

// - - - - HISTÓRIA - - - -

async function listarHistorias() {
    return requisicaoAJAX("/dashboard/ajax/historias/");
}

async function novaHistoria(formulario) {
    return requisicaoAJAX("/dashboard/ajax/historias/criar/", {
        method: "POST",
        body: new FormData(formulario)
    });
}

async function editarHistoria(id, formulario) {
    return requisicaoAJAX(`/dashboard/ajax/historias/${id}/editar/`, {
        method: "POST",
        body: new FormData(formulario)
    });
}

async function removerHistoria(id) {
    return requisicaoAJAX(`/dashboard/ajax/historias/${id}/excluir/`, {
        method: "POST"
    });
}

// - - - - USUÁRIOS - - - -

async function listarUsuarios() {
    return requisicaoAJAX("/dashboard/ajax/usuarios/");
}

async function novoUsuario(formulario) {
    return requisicaoAJAX("/dashboard/ajax/usuarios/criar/", {
        method: "POST",
        body: new FormData(formulario)
    });
}

async function editarUsuario(id, formulario) {
    return requisicaoAJAX(`/dashboard/ajax/usuarios/${id}/editar/`, {
        method: "POST",
        body: new FormData(formulario)
    });
}

async function removerUsuario(id) {
    return requisicaoAJAX(`/dashboard/ajax/usuarios/${id}/excluir/`, {
        method: "POST"
    });
}

// - - - - CONTATOS - - - -

async function listarContatos() {
    return requisicaoAJAX("/dashboard/ajax/contatos/");
}

async function enviarContato(formulario) {
    return requisicaoAJAX("/dashboard/ajax/contatos/criar/", {
        method: "POST",
        body: new FormData(formulario)
    });
}