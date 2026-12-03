// JavaScript do cliente - Prova Pratica Individual de DW2.
//
// Este arquivo e carregado em todas as paginas, pela base. Por isso o
// codigo confere se os elementos existem antes de usa-los.

var lista = document.getElementById("lista");
var botaoAtualizar = document.getElementById("atualizar");


// Escreve uma mensagem na tela, sem recarregar a pagina.
function mostrarAviso(texto) {
  var aviso = document.getElementById("aviso-js");

  if (aviso) {
    aviso.textContent = texto;
  }
}


// Esvazia a lista e a redesenha com os dados recebidos.
// "dados" e um array de objetos, como o que a API devolve.
function desenharLista(dados) {
  lista.innerHTML = "";

  for (var i = 0; i < dados.length; i = i + 1) {
    var item = document.createElement("li");
    item.textContent = dados[i].nome + " — " + dados[i].tema;
    lista.appendChild(item);
  }

  mostrarAviso(dados.length + " registro(s) lido(s) sem recarregar a página.");
}


if (botaoAtualizar && lista) {

  botaoAtualizar.addEventListener("click", function () {

    // ===== ITEM 8 ===================================================
    // Ao clicar no botao, peca a lista a API, no endereco
    // /api/palestrantes, e redesenhe a lista da pagina com o que chegar,
    // SEM recarregar. Use as funcoes que ja existem neste arquivo.
    // Se nao for possivel falar com o servidor, avise na tela.
    // ================================================================
// Espera o documento carregar completamente
document.addEventListener("DOMContentLoaded", function () {

  // Seleciona o botão de atualizar pelo id
  const botaoAtualizar = document.getElementById("atualizar");

  // Adiciona o evento de clique ao botão
  botaoAtualizar.addEventListener("click", function () {

    // Faz a requisição GET para a API buscando os palestrantes
    fetch("/api/palestrantes")
      .then(response => {
        if (!response.ok) {
          throw new Error("Erro ao carregar a lista"); // Se não OK, dispara erro
        }
        return response.json(); // Converte resposta para JSON
      })
      .then(palestrantes => {
        // Pega o elemento que contém a lista
        const lista = document.getElementById("lista");
        lista.innerHTML = ""; // Limpa lista atual

        // Verifica se a lista está vazia
        if (palestrantes.length === 0) {
          lista.innerHTML = "<p>Nenhum palestrante cadastrado.</p>"; // Mensagem se vazio
        } else {
          // Para cada palestrante, cria um item na lista com nome, tema, minutos, editar, excluir
          palestrantes.forEach(p => {
            const li = document.createElement("li");
            li.innerHTML = `
              <strong>${p.nome}</strong> — ${p.tema} — ${p.minutos}
              <a href="/editar/${p.id}">editar</a>
              <form method="post" action="/excluir/${p.id}">
                <button type="submit">excluir</button>
              </form>
            `;
            lista.appendChild(li);
          });
        }

        // Atualiza a mensagem informativa com o número de registros carregados
        const aviso = document.getElementById("aviso-js");
        aviso.textContent = `${palestrantes.length} registro(s) lido(s) sem recarregar a página.`;
      })
      .catch(error => {
        // Se deu erro na requisição, mostra mensagem de erro
        const aviso = document.getElementById("aviso-js");
        aviso.textContent = "Não foi possível atualizar a lista.";
      });

  });

});

  });

}
