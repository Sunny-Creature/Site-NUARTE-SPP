const CONFIGURACAO = {
    eventos: {
        titulo: "Eventos",
        chave: "eventos",
        url: "/dashboard/ajax/eventos/",
        campos: [
            { nome: "titulo", label: "Título", tipo: "text" },
            { nome: "descricao", label: "Descrição", tipo: "textarea" },
            { nome: "imagem", label: "Imagem", tipo: "file" },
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
            { nome: "icone", label: "Ícone", tipo: "file" },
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
            { nome: "icone", label: "Ícone", tipo: "file" }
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

let recursoAtual = "";
let versaoCarregamento = 0;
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

function temPermissao(acao) {
    return document.getElementById("recurso").selectedOptions[0]?.dataset[acao] === "true";
}

async function carregarRegistros() {
    const versao = ++versaoCarregamento;
    const configuracao = CONFIGURACAO[recursoAtual];

    const tabela = document.getElementById("tabela");
    const carregando = document.getElementById("carregando");
    const botaoNovo = document.getElementById("btnNovo");

    if (!configuracao) {
        carregando.style.display = "none";
        botaoNovo.style.display = "none";
        tabela.textContent = "Nenhum recurso disponível para este perfil.";
        return;
    }
    carregando.style.display = "block";
    tabela.innerHTML = "";

    botaoNovo.style.display = (configuracao.somenteLeitura || !temPermissao("add"))
        ? "none"
        : "block";

    try {
        const resposta = await requisicaoAJAX(configuracao.url);

        const registros = resposta[configuracao.chave] || [];

        if (versao === versaoCarregamento) {
            tabela.innerHTML = gerarTabela(registros, configuracao);
            const contador = document.querySelector(`[data-contagem="${recursoAtual}"]`);
            if (contador) contador.textContent = registros.length;
        }

    } catch (erro) {
        if (versao === versaoCarregamento) mostrarMensagem(erro.message, "danger");
    } finally {
        if (versao === versaoCarregamento) carregando.style.display = "none";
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

    if (!configuracao.somenteLeitura && (temPermissao("change") || temPermissao("delete"))) {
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

        if (!configuracao.somenteLeitura && (temPermissao("change") || temPermissao("delete"))) {
            if (registro.is_superuser) {
                html += '<td>Administrador</td>';
            } else {
            html += `
                <td class="text-nowrap">
                    ${temPermissao("change") ? `
                    <button
                        class="btn btn-sm btn-warning"
                        onclick="abrirEdicao(${registro.id})"
                    >
                        Editar
                    </button>` : ""}
                    ${temPermissao("delete") ? `<button
                        class="btn btn-sm btn-danger"
                        onclick="excluirRegistro(${registro.id})"
                    >
                        Excluir
                    </button>` : ""}
                </td>
            `;
            }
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
        if ((campo.apenasNovo && registro) || (campo.nome === "is_active" && !registro)) {
            return;
        }

        const valor = registro
            ? registro[campo.nome] ?? ""
            : "";

        const obrigatorio = ((campo.tipo === "file" && campo.required && !registro) ||
            (campo.tipo !== "file" && campo.tipo !== "checkbox" && !["link","first_name","last_name"].includes(campo.nome)))
            ? "required"
            : "";

        html += `<div class="mb-3">`;
        html += `<label for="campo-${campo.nome}" class="form-label">${escaparHTML(campo.label)}</label>`;

        if (campo.tipo === "textarea") {
            html += `
                <textarea
                    class="form-control"
                    id="campo-${campo.nome}"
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
                        id="campo-${campo.nome}"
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
                    ${campo.tipo === "file" ? 'accept="image/*"' : ""}
                    id="campo-${campo.nome}"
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
    if (!temPermissao("add")) return;
    registroAtual = null;
    document.getElementById("erroFormulario").textContent = "";
    document.getElementById("erroFormulario").className = "";

    document.getElementById("tituloFormulario").textContent =
        `Novo registro — ${CONFIGURACAO[recursoAtual].titulo}`;

    document.getElementById("camposFormulario").innerHTML =
        gerarCamposFormulario();

    document.getElementById("modalFormulario").showModal();
}

async function abrirEdicao(id) {
    if (!temPermissao("change")) return;
    document.getElementById("erroFormulario").textContent = "";
    document.getElementById("erroFormulario").className = "";
    const recurso = recursoAtual;
    const configuracao = CONFIGURACAO[recursoAtual];

    try {
        const resposta = await requisicaoAJAX(configuracao.url);

        const registros = resposta[configuracao.chave] || [];

        if (recurso !== recursoAtual) return;
        registroAtual = registros.find(registro => registro.id === id);

        if (!registroAtual) {
            throw new Error("Registro não encontrado.");
        }

        document.getElementById("tituloFormulario").textContent =
            `Editar registro — ${configuracao.titulo}`;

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
        if (campo.tipo === "checkbox" && formulario.elements[campo.nome]) {
            dados.set(
                campo.nome,
                formulario.elements[campo.nome].checked ? "on" : ""
            );
        }
    });

    const url = registroAtual
        ? `${configuracao.url}${registroAtual.id}/editar/`
        : `${configuracao.url}criar/`;

    const botaoSalvar = formulario.querySelector('button[type="submit"]');
    botaoSalvar.disabled = true;
    const erroFormulario = document.getElementById("erroFormulario");
    erroFormulario.textContent = "";
    erroFormulario.className = "";
    try {
        await requisicaoAJAX(url, {
            method: "POST",
            body: dados
        });

        document.getElementById("modalFormulario").close();

        mostrarMensagem("Operação realizada com sucesso!");

        await carregarRegistros();

    } catch (erro) {
        erroFormulario.className = "alert alert-danger";
        erroFormulario.textContent = erro.message;
    } finally {
        botaoSalvar.disabled = false;
    }
}

async function excluirRegistro(id) {
    if (!temPermissao("delete")) return;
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

    recursoAtual = document.getElementById("recurso").value;
    carregarRegistros();
});