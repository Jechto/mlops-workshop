<!--
  The four axes of scale: Module 4's backbone figure.
  A centre ("one of everything") with one arm per axis, each naming the axis,
  where it stops scaling (the bottleneck) and the capability that moves it.

  Usage in any deck in slides/:
    <ScaleAxes />                    all four axes
    <ScaleAxes active="runs" />      one axis lit, the others dimmed
    <ScaleAxes :detail="false" />    axis names only (small version)
-->
<script setup lang="ts">
import { computed } from 'vue'

const props = withDefaults(defineProps<{
  active?: 'runs' | 'data' | 'users' | 'change' | null
  detail?: boolean
}>(), { active: null, detail: true })

const AXES = [
  { id: 'runs', area: 'n', name: 'More runs', neck: 'compute', cap: 'sweeps, HPO, a scheduler' },
  { id: 'data', area: 'e', name: 'More data', neck: 'memory and I/O', cap: 'data loading, formats, distributed training' },
  { id: 'users', area: 's', name: 'More users', neck: 'latency and cost per request', cap: 'batching, caching, quantisation, replicas' },
  { id: 'change', area: 'w', name: 'More change', neck: 'people', cap: 'automation: CI, quality gates, retraining' },
] as const

const arms = computed(() => AXES.map(a => ({
  ...a,
  state: props.active === null ? 'plain' : props.active === a.id ? 'on' : 'off',
})))
</script>

<template>
  <div class="axes" :class="{ compact: !detail }">
    <div class="centre">one run<br>one dataset<br>one user<br>one team</div>
    <div class="arrow ar-n">↑</div>
    <div class="arrow ar-e">→</div>
    <div class="arrow ar-s">↓</div>
    <div class="arrow ar-w">←</div>
    <div v-for="a in arms" :key="a.id" class="arm" :class="[a.state]" :style="{ gridArea: a.area }">
      <div class="name">{{ a.name }}</div>
      <template v-if="detail">
        <div class="row"><span class="lbl">stops at</span> {{ a.neck }}</div>
        <div class="row"><span class="lbl">moved by</span> {{ a.cap }}</div>
      </template>
    </div>
  </div>
</template>

<style scoped>
.axes {
  display: grid;
  grid-template-columns: 1fr 26px 112px 26px 1fr;
  grid-template-rows: auto 22px auto 22px auto;
  grid-template-areas:
    ".  .  n  .  ."
    ".  .  an .  ."
    "w  aw c  ae e"
    ".  .  as .  ."
    ".  .  s  .  .";
  align-items: center;
  justify-items: center;
  font-size: 0.8rem;
}
.centre {
  grid-area: c;
  width: 112px;
  height: 92px;
  border-radius: 50%;
  background: var(--ink, #1d1d1f);
  color: #fff;
  display: grid;
  place-items: center;
  text-align: center;
  font-size: 0.7rem;
  line-height: 1.25;
}
.arrow { color: var(--dtu, #990000); font-size: 1.1rem; font-weight: 700; line-height: 1; }
.ar-n { grid-area: an; }
.ar-e { grid-area: ae; }
.ar-s { grid-area: as; }
.ar-w { grid-area: aw; }
.arm {
  width: 250px;
  border-top: 2px solid var(--ink, #1d1d1f);
  background: #fff;
  padding: 0.35rem 0.6rem 0.45rem;
  transition: opacity 0.2s;
}
.compact .arm { width: 150px; text-align: center; }
.arm .name { font-weight: 700; font-size: 0.95rem; }
.arm .row { margin-top: 0.12rem; line-height: 1.3; }
.arm .lbl {
  display: inline-block;
  width: 4.6rem;
  font-size: 0.62rem;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--dtu, #990000);
}
.arm.on { border-top-color: var(--dtu, #990000); background: #f7e9e9; }
.arm.on .name { color: var(--dtu, #990000); }
.arm.off { opacity: 0.35; }
</style>
