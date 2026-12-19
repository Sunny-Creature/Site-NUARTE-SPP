const CONFIGURACAO = {
    eventos: {
        titulo: "Eventos",
        chave: "eventos",
        url: "/dashboard/ajax/eventos/",
        campos: [
            { nome: "titulo", label: "Título", tipo: "text" },
            { nome: "descricao", label: "Descrição", tipo: "textarea" },
            { nome: "imagem", label: "Imagem", tipo: "file", required: true },
            { nome: "data", label: "Data", tipo: "date" },
            { nome: "link", label: "Link", tipo: "url" }
        ]
    },

    grupos: {
        titulo: "Grupos",
        chave: "grupos",
        url: "/dashboard/ajax/grupos/",
        campos: [
            { nome: "nome", label: "Nome", tipo: "text" },
            { nome: "descricao", label: "Descrição", tipo: "textarea" },
            { nome: "icone", label: "Ícone", tipo: "file", required: true },
            { nome: "imagem", label: "Imagem", tipo: "file" }
        ]
    },

    coordenadores: {
        titulo: "Coordenadores",
        chave: "coordenadores",
        url: "/dashboard/ajax/coordenadores/",
        campos: [
            { nome: "nome", label: "Nome", tipo: "text" },
            { nome: "biografia", label: "Biografia", tipo: "textarea" },
            { nome: "icone", label: "Ícone", tipo: "file", required: true }
        ]
    },

    historias: {
        titulo: "Histórias",
        chave: "historias",
        url: "/dashboard/ajax/historias/",
        campos: [
            { nome: "resumo", label: "Resumo", tipo: "text" },
            { nome: "descricao", label: "Descrição", tipo: "textarea" },
            { nome: "imagem", label: "Imagem", tipo: "file" }
        ]
    },

    usuarios: {
        titulo: "Usuários",
        chave: "usuarios",
        url: "/dashboard/ajax/usuarios/",
        campos: [
            { nome: "username", label: "Nome de usuário", tipo: "text" },
            { nome: "first_name", label: "Primeiro nome", tipo: "text" },
            { nome: "last_name", label: "Sobrenome", tipo: "text" },
            { nome: "email", label: "E-mail", tipo: "email" },
            { nome: "icone_usuario", label: "Ícone do usuário", tipo: "file" },
            { nome: "is_active", label: "Usuário ativo", tipo: "checkbox" },
            { nome: "password1", label: "Senha", tipo: "password", apenasNovo: true },
            { nome: "password2", label: "Confirmar senha", tipo: "password", apenasNovo: true }
        ]
    },

    contatos: {
        titulo: "Contatos recebidos",
        chave: "contatos",
        url: "/dashboard/ajax/contatos/",
        somenteLeitura: true,
        campos: [
            { nome: "nome", label: "Nome", tipo: "text" },
            { nome: "mensagem", label: "Mensagem", tipo: "textarea" },
            { nome: "data_envio", label: "Data", tipo: "date" },
            { nome: "hora_envio", label: "Horário", tipo: "text" }
        ]
    }
};

let recursoAtual = "eventos";
let registroAtual = null;

function escaparHTML(valor) {
    return String(valor ?? "").replace(/[&<>"']/g, caractere => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[caractere]);
}

function mostrarMensagem(texto, tipo = "success") {
    const elemento = document.getElementById("mensagem");

    elemento.innerHTML = `
        <div class="alert alert-${tipo}" role="alert">
            ${escaparHTML(texto)}
        </div>
    `;
}

async function carregarRegistros() {
    const configuracao = CONFIGURACAO[recursoAtual];

    const tabela = document.getElementById("tabela");
    const carregando = document.getElementById("carregando");
    const botaoNovo = document.getElementById("btnNovo");

    carregando.style.display = "block";
    tabela.innerHTML = "";

    botaoNovo.style.display = configuracao.somenteLeitura
        ? "none"
        : "block";

    try {
        const resposta = await requisicaoAJAX(configuracao.url);

        const registros = resposta[configuracao.chave] || [];

        tabela.innerHTML = gerarTabela(registros, configuracao);

    } catch (erro) {
        mostrarMensagem(erro.message, "danger");
    } finally {
        carregando.style.display = "none";
    }
}

function gerarTabela(registros, configuracao) {
    if (!registros.length) {
        return `
            <p class="text-muted">
                Nenhum registro encontrado.
            </p>
        `;
    }

    const campos = configuracao.campos;

    let html = `
        <table class="table table-striped table-hover align-middle">
            <thead>
                <tr>
                    <th>ID</th>
    `;

    campos.forEach(campo => {
        if (campo.tipo !== "file" && campo.tipo !== "password") {
            html += `<th>${escaparHTML(campo.label)}</th>`;
        }
    });

    if (!configuracao.somenteLeitura) {
        html += "<th>Ações</th>";
    }

    html += "</tr></thead><tbody>";

    registros.forEach(registro => {
        html += `<tr><td>${registro.id}</td>`;

        campos.forEach(campo => {
            if (campo.tipo === "file" || campo.tipo === "password") {
                return;
            }

            let valor = registro[campo.nome];

            if (campo.tipo === "checkbox") {
                valor = valor ? "Sim" : "Não";
            }

            html += `<td>${escaparHTML(valor)}</td>`;
        });

        if (!configuracao.somenteLeitura) {
            html += `
                <td class="text-nowrap">
                    <button
                        class="btn btn-sm btn-warning"
                        onclick="abrirEdicao(${registro.id})"
                    >
                        Editar
                    </button>

                    <button
                        class="btn btn-sm btn-danger"
                        onclick="excluirRegistro(${registro.id})"
                    >
                        Excluir
                    </button>
                </td>
            `;
        }

        html += "</tr>";
    });

    html += "</tbody></table>";

    return html;
}

function gerarCamposFormulario(registro = null) {
    const configuracao = CONFIGURACAO[recursoAtual];

    let html = "";

    configuracao.campos.forEach(campo => {
        if (campo.apenasNovo && registro) {
            return;
        }

        const valor = registro
            ? registro[campo.nome] ?? ""
            : "";

        const obrigatorio = campo.required && !registro
            ? "required"
            : "";

        html += `<div class="mb-3">`;
        html += `<label class="form-label">${escaparHTML(campo.label)}</label>`;

        if (campo.tipo === "textarea") {
            html += `
                <textarea
                    class="form-control"
                    name="${campo.nome}"
                    rows="3"
                    ${obrigatorio}
                >${escaparHTML(valor)}</textarea>
            `;
        } else if (campo.tipo === "checkbox") {
            html += `
                <div class="form-check">
                    <input
                        class="form-check-input"
                        type="checkbox"
                        name="${campo.nome}"
                        ${valor ? "checked" : ""}
                    >
                </div>
            `;
        } else {
            html += `
                <input
                    class="form-control"
                    type="${campo.tipo}"
                    name="${campo.nome}"
                    ${campo.tipo !== "file" && campo.tipo !== "password"
                        ? `value="${escaparHTML(valor)}"`
                        : ""}
                    ${obrigatorio}
                >
            `;
        }

        if (campo.tipo === "file" && valor) {
            html += `
                <small class="text-muted">
                    Já existe um arquivo cadastrado. Envie outro somente se quiser substituí-lo.
                </small>
            `;
        }

        html += "</div>";
    });

    return html;
}

function abrirNovo() {
    registroAtual = null;

    document.getElementById("tituloFormulario").textContent =
        `Novo ${CONFIGURACAO[recursoAtual].titulo}`;

    document.getElementById("camposFormulario").innerHTML =
        gerarCamposFormulario();

    document.getElementById("modalFormulario").showModal();
}

async function abrirEdicao(id) {
    const configuracao = CONFIGURACAO[recursoAtual];

    try {
        const resposta = await requisicaoAJAX(configuracao.url);

        const registros = resposta[configuracao.chave] || [];

        registroAtual = registros.find(registro => registro.id === id);

        if (!registroAtual) {
            throw new Error("Registro não encontrado.");
        }

        document.getElementById("tituloFormulario").textContent =
            `Editar ${configuracao.titulo}`;

        document.getElementById("camposFormulario").innerHTML =
            gerarCamposFormulario(registroAtual);

        document.getElementById("modalFormulario").showModal();

    } catch (erro) {
        mostrarMensagem(erro.message, "danger");
    }
}

async function salvarRegistro(evento) {
    evento.preventDefault();

    const configuracao = CONFIGURACAO[recursoAtual];

    const formulario = document.getElementById("formCrud");
    const dados = new FormData(formulario);

    // Garante que checkbox desmarcado seja enviado como falso.
    configuracao.campos.forEach(campo => {
        if (campo.tipo === "checkbox") {
            dados.set(
                campo.nome,
                formulario.elements[campo.nome].checked ? "on" : ""
            );
        }
    });

    const url = registroAtual
        ? `${configuracao.url}${registroAtual.id}/editar/`
        : `${configuracao.url}criar/`;

    try {
        await requisicaoAJAX(url, {
            method: "POST",
            body: dados
        });

        document.getElementById("modalFormulario").close();

        mostrarMensagem("Operação realizada com sucesso!");

        await carregarRegistros();

    } catch (erro) {
        mostrarMensagem(erro.message, "danger");
    }
}

async function excluirRegistro(id) {
    if (!confirm("Deseja realmente excluir este registro?")) {
        return;
    }

    const configuracao = CONFIGURACAO[recursoAtual];

    try {
        await requisicaoAJAX(
            `${configuracao.url}${id}/excluir/`,
            {
                method: "POST"
            }
        );

        mostrarMensagem("Registro excluído com sucesso!");

        await carregarRegistros();

    } catch (erro) {
        mostrarMensagem(erro.message, "danger");
    }
}

document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("recurso").addEventListener("change", evento => {
        recursoAtual = evento.target.value;
        carregarRegistros();
    });

    document.getElementById("btnNovo").addEventListener("click", abrirNovo);

    document.getElementById("btnCancelar").addEventListener("click", () => {
        document.getElementById("modalFormulario").close();
    });

    document.getElementById("formCrud").addEventListener(
        "submit",
        salvarRegistro
    );

    carregarRegistros();
});