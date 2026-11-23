<!--
  The nine-stage ML workflow with feedback loops, redrawn after Amershi et al., ICSE-SEIP 2019, Fig. 1.
    <AmershiStages />            default width 880 px
  Styling goes through inline styles only (UnoCSS attributify would eat presentation attributes).
-->
<script setup lang="ts">
withDefaults(defineProps<{ width?: number }>(), { width: 880 })

const stages = [
  ['Model', 'requirements'], ['Data', 'collection'], ['Data', 'cleaning'], ['Data', 'labelling'], ['Feature', 'engineering'],
  ['Model', 'training'], ['Model', 'evaluation'], ['Model', 'deployment'], ['Model', 'monitoring'],
]
const W = 82, H = 54, GAP = 16, Y = 40
const x = (i: number) => 4 + i * (W + GAP)
const cx = (i: number) => x(i) + W / 2
// feedback loops drawn under the row: [from, to, depth]
const loops: [number, number, number][] = [[8, 1, 70], [6, 5, 26], [6, 4, 44], [8, 0, 92]]
const arc = ([a, b, d]: [number, number, number]) => {
  const y0 = Y + H
  return `M ${cx(a)} ${y0} C ${cx(a)} ${y0 + d}, ${cx(b)} ${y0 + d}, ${cx(b)} ${y0 + 6}`
}
const mid = `ams-arrow-${Math.random().toString(36).slice(2, 8)}`
const arrow = `url(#${mid})`
</script>

<template>
  <svg :width="width" viewBox="0 0 880 172" role="img" aria-label="Nine stages of the ML workflow with feedback loops" style="display: block; overflow: visible">
    <defs>
      <marker :id="mid" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 0 L 10 5 L 0 10 z" style="fill: #6b6b70" />
      </marker>
    </defs>

    <!-- legend: data-oriented vs model-oriented stages -->
    <rect x="4" y="8" width="14" height="14" rx="3" style="fill: rgba(153, 0, 0, 0.08); stroke: #990000; stroke-width: 1.5px" />
    <text x="24" y="20" style="font-size: 12px; fill: #333">data-oriented</text>
    <rect x="130" y="8" width="14" height="14" rx="3" style="fill: #e4dcd2; stroke: #cfc8c0; stroke-width: 1.5px" />
    <text x="150" y="20" style="font-size: 12px; fill: #333">model-oriented</text>

    <g v-for="(s, i) in stages" :key="i">
      <rect :x="x(i)" :y="Y" :width="W" :height="H" rx="6"
        :style="{ fill: i >= 1 && i <= 3 ? 'rgba(153, 0, 0, 0.08)' : '#e4dcd2', stroke: i >= 1 && i <= 3 ? '#990000' : '#cfc8c0', strokeWidth: '1.5px' }" />
      <text v-for="(t, j) in s" :key="j" :x="cx(i)" :y="Y + H / 2 + 4 + (j - 0.5) * 15"
        style="font-size: 12px; font-weight: 600; text-anchor: middle; fill: #333; font-family: Inter, sans-serif">{{ t }}</text>
      <line v-if="i < stages.length - 1" :x1="x(i) + W + 1" :y1="Y + H / 2" :x2="x(i + 1) - 2" :y2="Y + H / 2"
        :marker-end="arrow" style="stroke: #6b6b70; stroke-width: 1.8px" />
    </g>

    <path v-for="(l, i) in loops" :key="'l' + i" :d="arc(l)" :marker-end="arrow"
      style="fill: none; stroke: #990000; stroke-width: 1.6px; stroke-dasharray: 5 4" />
    <text x="876" y="170" style="font-size: 11px; font-style: italic; text-anchor: end; fill: #990000">feedback loops</text>
  </svg>
</template>
