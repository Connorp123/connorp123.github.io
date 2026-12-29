import { CubeVisualizer } from "../../classes/CubeVisualizer.js";
import { createCubeAnimation } from "./helpers/cube-page-helper.js";

const visualizer = new CubeVisualizer({
    container:    document.getElementById("sketch"),
    label:        "A Rubik's Cube turning one side at a time until every side shows stripes.",
    numCubes:     1,
    loadFromFile: true,
    fileName:     "vertical-stripes.json"
});

createCubeAnimation(visualizer);
