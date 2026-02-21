boton = document.getElementById("numero");
parrafo = document.getElementById("resultado");

console.log("Hola");

boton.addEventListener("click", async () => {
    const resultado = await fetch("/api/");
    const texto = await resultado.text();
    parrafo.textContent = texto;
}) 