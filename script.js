// 1. Cardápio inicial 
let cardapio = JSON.parse(localStorage.getItem("cardapioCafeteria")) || [
  { id: 1, nome: "Café Expresso", categoria: "Bebidas", preco: 5.00 },
  { id: 2, nome: "Cappuccino Cremoso", categoria: "Bebidas", preco: 9.50 },
  { id: 3, nome: "Iced Latte", categoria: "Bebidas", preco: 11.00 },
  { id: 4, nome: "Pão de Queijo", categoria: "Salgados", preco: 4.50 },
  { id: 5, nome: "Croissant de Frango", categoria: "Salgados", preco: 8.50 },
  { id: 6, nome: "Bolo de Cenoura", categoria: "Doces", preco: 7.00 }
];

let carrinho = [];
let categoriaAtual = "Todos";

// Referências do DOM
const gridCardapio = document.getElementById("grid-cardapio");
const listaCarrinho = document.getElementById("lista-carrinho");
const valorTotalEl = document.getElementById("valor-total");
const formProduto = document.getElementById("form-produto");
const mensagemErro = document.getElementById("mensagem-erro");

// 2. Renderizar Cardápio dinamicamente no DOM
function renderizarCardapio() {
  gridCardapio.innerHTML = "";

  const filtrados = categoriaAtual === "Todos"
    ? cardapio
    : cardapio.filter(item => item.categoria === categoriaAtual);

  filtrados.forEach(produto => {
    const card = document.createElement("div");
    card.classList.add("card-produto");

    card.innerHTML = `
      <div>
        <span class="tag">${produto.categoria}</span>
        <h4>${produto.nome}</h4>
        <p>R$ ${produto.preco.toFixed(2)}</p>
      </div>
      <button onclick="adicionarAoCarrinho(${produto.id})">Adicionar ao Pedido</button>
    `;

    gridCardapio.appendChild(card);
  });
}

// 3. Adicionar item ao carrinho e modificar DOM
function adicionarAoCarrinho(idProduto) {
  const produto = cardapio.find(p => p.id === idProduto);
  const itemExistente = carrinho.find(item => item.id === idProduto);

  if (itemExistente) {
    itemExistente.quantidade += 1;
  } else {
    carrinho.push({ ...produto, quantidade: 1 });
  }

  atualizarCarrinho();
}

// 4. Remover item do carrinho
function removerDoCarrinho(idProduto) {
  carrinho = carrinho.filter(item => item.id !== idProduto);
  atualizarCarrinho();
}

// 5. Atualizar interface do carrinho e soma total
function atualizarCarrinho() {
  listaCarrinho.innerHTML = "";
  let total = 0;

  carrinho.forEach(item => {
    const subtotal = item.preco * item.quantidade;
    total += subtotal;

    const li = document.createElement("li");
    li.innerHTML = `
      <span>${item.quantidade}x ${item.nome} (R$ ${subtotal.toFixed(2)})</span>
      <button class="btn-remover" onclick="removerDoCarrinho(${item.id})">X</button>
    `;
    listaCarrinho.appendChild(li);
  });

  valorTotalEl.textContent = total.toFixed(2);
}

// 6. Eventos de Filtro por Categoria
document.querySelectorAll(".btn-filtro").forEach(botao => {
  botao.addEventListener("click", () => {
    document.querySelector(".btn-filtro.ativo").classList.remove("ativo");
    botao.classList.add("ativo");
    categoriaAtual = botao.dataset.categoria;
    renderizarCardapio();
  });
});

// 7. Validação de Formulário e Cadastro de Produto
formProduto.addEventListener("submit", (event) => {
  event.preventDefault();

  const nome = document.getElementById("nome-produto").value.trim();
  const categoria = document.getElementById("categoria-produto").value;
  const preco = parseFloat(document.getElementById("preco-produto").value);

  if (nome === "" || isNaN(preco) || preco <= 0) {
    mensagemErro.textContent = "Preencha um nome válido e um preço maior que zero.";
    return;
  }

  mensagemErro.textContent = "";
  const novoProduto = {
    id: Date.now(),
    nome: nome,
    categoria: categoria,
    preco: preco
  };

  cardapio.push(novoProduto);
  localStorage.setItem("cardapioCafeteria", JSON.stringify(cardapio));
  formProduto.reset();
  renderizarCardapio();
});

// 8. Finalizar Pedido
document.getElementById("btn-finalizar").addEventListener("click", () => {
  const cliente = document.getElementById("nome-cliente").value.trim();
  const statusEl = document.getElementById("status-pedido");

  if (carrinho.length === 0) {
    statusEl.style.color = "#c62828";
    statusEl.textContent = "Adicione pelo menos um item ao carrinho!";
    return;
  }

  if (cliente === "") {
    statusEl.style.color = "#c62828";
    statusEl.textContent = "Por favor, informe o nome do cliente.";
    return;
  }

  statusEl.style.color = "#2e7d32";
  statusEl.textContent = `Pedido confirmado para ${cliente}! Total: R$ ${valorTotalEl.textContent}`;
  carrinho = [];
  document.getElementById("nome-cliente").value = "";
  atualizarCarrinho();
});

// Inicializa a página
renderizarCardapio();
