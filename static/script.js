async function carregarDados() {
    let resp = await fetch("/dados");
    let data = await resp.json();
    
    let conteudo = document.getElementById("conteudo");
    conteudo.innerHTML = "";

    if (data.erro) {
        conteudo.innerHTML = `<p>Erro: ${data.erro}</p>`;
        return;
    }

    data.forEach(time => {
        conteudo.innerHTML += `
            <div class="card">
                <h2>${time.time.nome_popular}</h2>
                <p>Posição: ${time.posicao}</p>
                <p>Pontos: ${time.pontos}</p>
                <p>Vitórias: ${time.vitorias}</p>
                <p>Derrotas: ${time.derrotas}</p>
            </div>
        `;
    });
}

carregarDados();
