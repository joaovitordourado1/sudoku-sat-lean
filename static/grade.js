const casas = [...document.querySelectorAll("#grade input")];
const estado = document.querySelector("#estado");
const exemplo = JSON.parse(document.querySelector("#dados").textContent);
let versao = 0;

function atualizar(mensagem) {
  versao++;
  casas.forEach(casa => casa.removeAttribute("placeholder"));
  estado.textContent = mensagem;
}

document.querySelector("#grade").addEventListener("input", () => atualizar("Pistas editadas."));
document.querySelector("#exemplo").onclick = () => {
  exemplo.flat().forEach((d, i) => { casas[i].value = d || ""; });
  atualizar("Exemplo do professor carregado · 30 pistas.");
};
document.querySelector("#limpar").onclick = () => {
  casas.forEach(casa => { casa.value = ""; });
  atualizar("Grade vazia.");
};
document.querySelector("#resolver").onclick = async () => {
  atualizar("Resolvendo…");
  const pedido = versao;
  const invalida = casas.find(casa => casa.value !== "" && !/^[1-9]$/.test(casa.value));
  if (invalida) {
    estado.textContent = "Entrada inválida. Use um dígito de 1 a 9 ou deixe a casa vazia.";
    invalida.focus();
    return;
  }
  const grade = Array.from({length: 9}, (_, i) =>
    casas.slice(i * 9, i * 9 + 9).map(casa => Number(casa.value)));
  try {
    const resposta = await fetch("/resolver", {
      method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(grade)
    });
    const dados = await resposta.json();
    if (pedido !== versao) return;
    if (resposta.status === 400) {
      estado.textContent = "Entrada inválida. " + dados.mensagem;
    } else if (!resposta.ok) {
      throw new Error();
    } else if (dados.estado === "insatisfativel") {
      estado.textContent = "Sem solução. Há pistas incompatíveis.";
    } else {
      dados.solucao.flat().forEach((d, i) => {
        if (!casas[i].value) casas[i].placeholder = String(d);
      });
      estado.textContent = "Solucionado. Você pode editar as pistas e resolver novamente.";
    }
  } catch {
    if (pedido === versao) estado.textContent = "Falha ao consultar o solver. Tente novamente.";
  }
};
