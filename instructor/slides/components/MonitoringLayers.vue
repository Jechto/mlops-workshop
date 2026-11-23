<!--
  The four monitoring layers: the recurring figure of Module 3.
  System at the bottom, model at the top, with the outcome (mission) layer
  above them drawn dashed: mentioned, not exercised.

  Usage:
    <MonitoringLayers />                                   plain stack
    <MonitoringLayers :highlight="['System', 'Service']" /> highlight layers (others dim)
    <MonitoringLayers detail />                             add the example-signal column
    <MonitoringLayers :outcome="false" />                   hide the outcome layer
    <MonitoringLayers :width="420" />                       width in px
-->
<script setup lang="ts">
import { computed } from 'vue'

const props = withDefaults(defineProps<{
  highlight?: string[]
  detail?: boolean
  outcome?: boolean
  width?: number
}>(), {
  highlight: () => [],
  detail: false,
  outcome: true,
  width: 520,
})

const LAYERS = [
  { name: 'Outcome', q: 'Is the mission better off?', ex: 'analyst time per tile, missed targets', dashed: true },
  { name: 'Model', q: 'Are the predictions right?', ex: 'class mix, confidence, accuracy once labels arrive' },
  { name: 'Data', q: 'Do the inputs look like training data?', ex: 'brightness, contrast, missing bands' },
  { name: 'Service', q: 'Does the API answer?', ex: 'requests, errors, latency' },
  { name: 'System', q: 'Is the machine healthy?', ex: 'CPU, memory, disk, container up' },
]

const rows = computed(() => LAYERS
  .filter(l => props.outcome || l.name !== 'Outcome')
  .map(l => ({
    ...l,
    lit: props.highlight.includes(l.name),
    dim: props.highlight.length > 0 && !props.highlight.includes(l.name),
  })))
</script>

<template>
  <div class="ml-stack" :style="{ width: `${width}px` }">
    <div
      v-for="r in rows" :key="r.name"
      class="ml-row" :class="{ dashed: r.dashed, lit: r.lit, dim: r.dim, ml: r.name === 'Model' || r.name === 'Data' }"
    >
      <div class="ml-name">{{ r.name }}</div>
      <div class="ml-q">{{ r.q }}<div v-if="detail" class="ml-ex">{{ r.ex }}</div></div>
    </div>
    <div class="ml-axis">
      <span>software fails loudly</span>
      <span>ML fails silently</span>
    </div>
  </div>
</template>

<style scoped>
.ml-stack { display: flex; flex-direction: column; gap: 5px; position: relative; padding-right: 26px; }
.ml-row {
  display: grid;
  grid-template-columns: 6.2rem 1fr;
  align-items: center;
  border: 1.5px solid #cfc8c0;
  background: #fff;
  border-radius: 3px;
  padding: 0.42rem 0.7rem;
  font-size: 0.82rem;
  transition: opacity 0.2s;
}
.ml-row.ml { background: #f6eded; border-color: #dcbcbc; }
.ml-row.dashed { border-style: dashed; background: transparent; color: var(--muted, #6b6b70); }
.ml-row.lit { background: var(--dtu, #990000); border-color: var(--dtu, #990000); color: #fff; }
.ml-row.lit .ml-ex { color: #f3dada; }
.ml-row.dim { opacity: 0.35; }
.ml-name { font-weight: 700; letter-spacing: -0.01em; }
.ml-ex { font-size: 0.7rem; color: var(--muted, #6b6b70); margin-top: 1px; }
/* the arrow on the right: loud at the bottom, silent at the top */
.ml-axis {
  position: absolute;
  right: 0;
  top: 0;
  bottom: 0;
  width: 18px;
  display: flex;
  flex-direction: column-reverse;
  justify-content: space-between;
  align-items: center;
  border-left: 2px solid var(--line, #e6e2dd);
}
.ml-axis span {
  writing-mode: vertical-rl;
  transform: rotate(180deg);
  font-size: 0.58rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--muted, #6b6b70);
  background: var(--paper, #fbfaf8);
  padding: 4px 0;
}
</style>
