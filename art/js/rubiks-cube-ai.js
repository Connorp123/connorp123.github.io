import { CubeVisualizer } from "../../classes/CubeVisualizer.js";
import { GeneticController } from "../../classes/GeneticController.js";
import { createCubeAnimation } from "./helpers/cube-page-helper.js";

const POP_SIZE        = 100;
const DNA_LENGTH      = 30;
const SCRAMBLED_STATE = [
    ["R", "R", "R", "B", "B", "B", "O", "O", "O"],
    ["R", "R", "R", "G", "G", "G", "O", "O", "O"],
    ["W", "W", "W", "W", "W", "W", "W", "W", "W"],
    ["Y", "Y", "Y", "Y", "Y", "Y", "Y", "Y", "Y"],
    ["B", "B", "B", "O", "O", "O", "G", "G", "G"],
    ["B", "B", "B", "R", "R", "R", "G", "G", "G"]
];

const shared = {
    generations:       [],
    currentGeneration: -1
};
const stats  = document.getElementById("generation-stats");

const controller = new GeneticController({globalState: {shared}});
controller.createInitialPopulation({
    populationSize: POP_SIZE,
    dnaLength:      DNA_LENGTH
});

const visualizer = new CubeVisualizer({
    container:         document.getElementById("sketch"),
    label:             "A long row of Rubik's Cubes, all turning at once.",
    framesPerRotation: 5,
    cameraStart:       {
        x: -300,
        y: 30,
        z: -10
    }
});
showCurrentGeneration();

createCubeAnimation(visualizer, () => {
    if (!visualizer.isDone()) return;

    controller.evaluatePopulation({
        scoredPopulation: visualizer.getAllFitnessScores()
    });
    showScores();
    controller.breedNextPopulation();
    showCurrentGeneration();
});

function showCurrentGeneration() {
    visualizer.createCubesFromPopulation({
        population:    shared.generations[shared.currentGeneration],
        startingState: SCRAMBLED_STATE
    });
}

function showScores() {
    const generation  = shared.generations.length;
    const toPercent   = (score) => `${Math.round(score * 100)}%`;
    stats.textContent = `Generation ${generation} averaged ${toPercent(controller.avgFitness)}, ` +
        `and its best cube scored ${toPercent(controller.maxFitness)}. ` +
        `Now playing: generation ${generation + 1}.`;
}
