/** The Three.js version of what gallery-page-helper.js does for p5 sketches. */

export const createCubeAnimation = (visualizer, onFrame) => {
    setupCubeFullscreenButton(visualizer);

    const render = () => {
        if (onFrame) onFrame();
        visualizer.render();
        requestAnimationFrame(render);
    };
    requestAnimationFrame(render);
};

const setupCubeFullscreenButton = (visualizer) => {
    const button     = /** @type {HTMLButtonElement} */ document.getElementById("fullscreen");
    const canvas     = visualizer.canvas;
    let isFullscreen = false;

    const resize = () => {
        if (isFullscreen) {
            visualizer.resize(window.innerWidth, window.innerHeight);
        } else {
            visualizer.resize(visualizer.container.clientWidth, visualizer.container.clientHeight);
        }
    };

    button.addEventListener("click", () => {
        isFullscreen          = !isFullscreen;
        canvas.style.position = isFullscreen ? "fixed" : "";
        canvas.style.inset    = isFullscreen ? "0" : "";
        button.style.position = isFullscreen ? "fixed" : "";
        resize();
    });
    window.addEventListener("resize", resize);
};
