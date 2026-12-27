// Carga cada actividad H5P la primera vez que se abre su pestaña.
(function () {
  const { H5P } = H5PStandalone;
  const clase = document.getElementById("videos").dataset.clase;

  function cargar(pestana) {
    const video = pestana.dataset.video;
    const contenedor = document.getElementById(`h5p-container-${video}`);
    if (contenedor.dataset.estado) return;
    contenedor.dataset.estado = "cargando";

    new H5P(contenedor, {
      h5pJsonPath: `resources/h5p/clase${clase}/clase${clase}.${video}`,
      librariesPath: "resources/h5p/librerias",
      frameJs: "dist/frame.bundle.js",
      frameCss: "dist/styles/h5p.css",
    })
      .then(() => {
        contenedor.dataset.estado = "listo";
      })
      .catch((err) => {
        console.error("No se pudo cargar el contenido H5P:", err);
        contenedor.innerHTML =
          '<p class="error-video">No se pudo cargar el contenido interactivo. Recarga la página.</p>';
      });
  }

  const pestanas = document.querySelectorAll("#lista-videos .nav-link");
  pestanas.forEach((pestana) => {
    pestana.addEventListener("shown.bs.tab", () => cargar(pestana));
  });
  cargar(pestanas[0]);
})();
