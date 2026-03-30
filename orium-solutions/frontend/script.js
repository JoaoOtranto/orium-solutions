// ⚠️ Troca pela URL do Railway depois do deploy
const API_URL = "https://chic-comfort-production-4703.up.railway.app";

async function enviarContato() {
  const nome = document.getElementById("nome").value.trim();
  const email = document.getElementById("email").value.trim();
  const telefone = document.getElementById("telefone").value.trim();
  const mensagem = document.getElementById("mensagem").value.trim();
  const feedback = document.getElementById("feedback");

  if (!nome || !email || !mensagem) {
    feedback.style.color = "red";
    feedback.textContent = "Por favor, preencha nome, e-mail e mensagem.";
    return;
  }

  try {
    const res = await fetch(`${API_URL}/contato`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ nome, email, telefone, mensagem }),
    });

    if (res.ok) {
      feedback.style.color = "green";
      feedback.textContent = "✅ Mensagem enviada com sucesso!";
      // Limpa os campos
      ["nome", "email", "telefone", "mensagem"].forEach(
        (id) => (document.getElementById(id).value = ""),
      );
    } else {
      const err = await res.json();
      feedback.style.color = "red";
      feedback.textContent = "Erro: " + (err.detail || "Tente novamente.");
    }
  } catch (e) {
    feedback.style.color = "red";
    feedback.textContent = "Erro de conexão com o servidor.";
  }
}
