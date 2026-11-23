// Game content: the lifecycle stages, the capabilities a table can choose from,
// the modules that cover them, and the failure cards. Swap this file to reuse the
// game with another scenario. The card set below is written around a satellite
// imagery triage model (a CNN that sorts incoming tiles into 10 land-use classes).

export const TITLE = 'Failure-mode game';

export const STAGES = ['Data', 'Experiment', 'Train', 'Evaluate', 'Package', 'Deploy', 'Monitor', 'Feedback'];

export const CAPS = [
  'Data versioning',
  'Data validation',
  'Experiment tracking',
  'Pinned environment (containers)',
  'Model registry',
  'Automated build & deploy (CI/CD)',
  'Input drift monitoring',
  'Performance monitoring',
  'Feedback & relabelling process',
  'Scalable compute',
];

// Revealed in the debrief only. `color` is a CSS colour.
export const MODULES = {
  R: { name: 'Module 2 · Reproducibility', tag: 'M2', color: '#2f6db5' },
  M: { name: 'Module 3 · Monitoring', tag: 'M3', color: '#c0791b' },
  S: { name: 'Module 4 · Scalability', tag: 'M4', color: '#3f8f5a' },
  X: { name: 'Crosses modules', tag: 'X', color: '#7b4fa8' },
};

// `take` is the facilitators' answer, shown in the debrief: one answer, not the only right one.
export const CARDS = [
  { id: '1', mod: 'R', title: 'Which model was that?', take: { stage: 'Experiment', cap: 'Experiment tracking' },
    text: 'In March the model hit 91%. Today nobody can rebuild it: the training subset, the seed and the learning rate were never written down.' },
  { id: '2', mod: 'R', title: 'Works on my laptop', take: { stage: 'Train', cap: 'Pinned environment (containers)' },
    text: 'A colleague reruns your training script on the same data and gets 74% instead of 89%. Their machine has a newer torchvision with different default image transforms.' },
  { id: '3', mod: 'R', title: 'Too good to be true', take: { stage: 'Evaluate', cap: 'Data validation' },
    text: 'Evaluation reports 97%. Later it turns out that neighbouring tiles from the same scene ended up in both the training split and the test split.' },
  { id: '4', mod: 'M', title: 'New sensor, same model', take: { stage: 'Monitor', cap: 'Input drift monitoring' },
    text: 'The imagery provider recalibrates its sensor, and tiles arrive slightly brighter. For six weeks the model labels far more tiles "Industrial", and nobody notices.' },
  { id: '5', mod: 'M', title: 'Winter is coming', take: { stage: 'Monitor', cap: 'Performance monitoring' },
    text: 'In December, snow-covered fields are classified as "Pasture" instead of "AnnualCrop". Accuracy drops, but the team only finds out at the quarterly review.' },
  { id: '6', mod: 'M', title: 'Trusted too much', take: { stage: 'Feedback', cap: 'Feedback & relabelling process' },
    text: 'Analysts stop correcting the model\'s "River" predictions because it is usually right. The uncorrected labels feed the next retraining, and the errors grow.' },
  { id: '7', mod: 'S', title: 'The backlog', take: { stage: 'Deploy', cap: 'Scalable compute' },
    text: 'A collection of 2 million new tiles arrives at once. Inference on the single CPU server will take nine days, but the analysts need results this week.' },
  { id: '8', mod: 'S', title: 'One experiment a day', take: { stage: 'Train', cap: 'Scalable compute' },
    text: 'Training on the full dataset takes all night, so the team can try only one idea per day, and it stops exploring.' },
  { id: '9', mod: 'S', title: 'Which version is live?', take: { stage: 'Deploy', cap: 'Model registry' },
    text: 'Three analyst teams each run their own copy of the model. When someone reports a wrong label, nobody can say which model version produced it.' },
  { id: '10', mod: 'X', title: 'Copied by hand', take: { stage: 'Package', cap: 'Automated build & deploy (CI/CD)' },
    text: 'Deploying means copying model.pt to the server by hand. One Friday the wrong file is copied, and an untested model serves predictions all weekend.' },
  { id: '11', mod: 'X', title: 'Renamed folder', take: { stage: 'Data', cap: 'Data validation' },
    text: 'The data team renames the folder "HerbaceousVegetation" to "Herbaceous". The training pipeline silently drops the class and trains a 9-class model.' },
];

// Every table gets these cards, one per module.
export const DEFAULT_DEAL = ['1', '4', '7'];
