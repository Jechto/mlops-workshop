<!--
  How ML is learned vs how it runs, redrawn after Full Stack Deep Learning 2022, lecture 1.
    <MLJourney variant="line" />  courses and projects: a line, 90% of the time in "Develop model"
    <MLJourney variant="loop" />  the real world: deploy and monitor feed back into the data, and create the value
  Styling goes through inline styles only (UnoCSS attributify would eat presentation attributes).
-->
<script setup lang="ts">
import { computed } from 'vue'

const props = withDefaults(defineProps<{ variant?: 'line' | 'loop'; width?: number }>(), {
  variant: 'line',
  width: 860,
})

const R = 38
const mid = `mlj-arrow-${Math.random().toString(36).slice(2, 8)}`
const arrow = `url(#${mid})`
type Node = { id: string; label: string[]; x: number; y: number; hot?: boolean }

const nodes = computed<Node[]>(() => {
  const xs = [60, 200, 340, 480, 620, 760]
  if (props.variant === 'line') {
    const y = 95
    return [
      { id: 'select', label: ['Select', 'problem'], x: xs[0], y },
      { id: 'collect', label: ['Collect', 'data'], x: xs[1], y },
      { id: 'clean', label: ['Clean &', 'label'], x: xs[2], y },
      { id: 'develop', label: ['Develop', 'model'], x: xs[3], y, hot: true },
      { id: 'eval', label: ['Evaluate'], x: xs[4], y },
      { id: 'report', label: ['Report'], x: xs[5], y },
    ]
  }
  const top = 90, mid = 155, bot = 250
  return [
    { id: 'select', label: ['Select', 'problem'], x: xs[0], y: mid },
    { id: 'collect', label: ['Collect', 'data'], x: xs[1], y: mid },
    { id: 'clean', label: ['Clean &', 'label'], x: xs[2], y: top },
    { id: 'develop', label: ['Develop', 'model'], x: xs[3], y: top },
    { id: 'eval', label: ['Evaluate'], x: xs[4], y: mid },
    { id: 'report', label: ['Report'], x: xs[5], y: mid },
    { id: 'monitor', label: ['Monitor'], x: xs[2], y: bot, hot: true },
    { id: 'deploy', label: ['Deploy'], x: xs[3], y: bot, hot: true },
  ]
})

const edges = computed<[string, string][]>(() => {
  const chain: [string, string][] = [
    ['select', 'collect'], ['collect', 'clean'], ['clean', 'develop'], ['develop', 'eval'], ['eval', 'report'],
  ]
  return props.variant === 'line'
    ? chain
    : [...chain, ['eval', 'deploy'], ['deploy', 'monitor'], ['monitor', 'collect']]
})

const user = { x: 410, y: 315 }
const height = computed(() => (props.variant === 'line' ? 180 : 360))
const byId = computed(() => Object.fromEntries(nodes.value.map(n => [n.id, n])))

function seg(a: { x: number; y: number }, b: { x: number; y: number }, ra = R, rb = R + 4) {
  const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy)
  const ux = dx / d, uy = dy / d
  return { x1: a.x + ux * ra, y1: a.y + uy * ra, x2: b.x - ux * rb, y2: b.y - uy * rb }
}

const lines = computed(() => edges.value.map(([a, b]) => seg(byId.value[a], byId.value[b])))
const userLines = computed(() =>
  props.variant === 'loop'
    ? [seg(byId.value.deploy, user, R, 22), seg(user, byId.value.monitor, 18, R + 4)]
    : [],
)
const dev = computed(() => byId.value.develop)
const selfLoop = computed(() => {
  const { x, y } = dev.value
  return `M ${x - 14} ${y - R} C ${x - 30} ${y - R - 42}, ${x + 40} ${y - R - 42}, ${x + 24} ${y - R + 6}`
})
</script>

<template>
  <svg :width="width" :viewBox="`0 0 820 ${height}`" role="img" :aria-label="variant === 'line' ? 'ML as taught: a line' : 'ML in the real world: a loop'" style="display: block; overflow: visible">
    <defs>
      <marker :id="mid" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 0 L 10 5 L 0 10 z" style="fill: #6b6b70" />
      </marker>
    </defs>

    <!-- highlighted region -->
    <g v-if="variant === 'line'">
      <rect :x="dev.x - 62" y="8" width="124" height="170" rx="4" style="fill: rgba(153, 0, 0, 0.08); stroke: #990000; stroke-width: 1.5px" />
      <text :x="dev.x" y="166" style="font-size: 14px; font-weight: 700; text-anchor: middle; fill: #990000">90% of the time</text>
    </g>
    <g v-else>
      <rect x="275" y="195" width="270" height="160" rx="4" style="fill: rgba(153, 0, 0, 0.08); stroke: #990000; stroke-width: 1.5px" />
      <text x="287" y="330" style="font-size: 13px; font-weight: 700; fill: #990000">This is what</text>
      <text x="287" y="346" style="font-size: 13px; font-weight: 700; fill: #990000">creates value</text>
      <circle :cx="user.x" :cy="user.y" r="18" style="fill: #990000" />
      <circle :cx="user.x" :cy="user.y - 5" r="6" style="fill: white" />
      <path :d="`M ${user.x - 10} ${user.y + 11} Q ${user.x} ${user.y - 4} ${user.x + 10} ${user.y + 11}`" style="fill: white" />
      <text :x="user.x + 26" :y="user.y + 5" style="font-size: 13px; fill: #1d1d1f">User</text>
      <line v-for="(l, i) in userLines" :key="'u' + i" :x1="l.x1" :y1="l.y1" :x2="l.x2" :y2="l.y2" :marker-end="arrow" style="stroke: #6b6b70; stroke-width: 2px; stroke-dasharray: 5 4" />
    </g>

    <line v-for="(l, i) in lines" :key="i" :x1="l.x1" :y1="l.y1" :x2="l.x2" :y2="l.y2" :marker-end="arrow" style="stroke: #6b6b70; stroke-width: 2px" />
    <path :d="selfLoop" :marker-end="arrow" style="fill: none; stroke: #6b6b70; stroke-width: 2px; stroke-dasharray: 5 4" />

    <g v-for="n in nodes" :key="n.id">
      <circle :cx="n.x" :cy="n.y" :r="R" :style="{ fill: n.hot ? '#990000' : '#e4dcd2', stroke: 'white', strokeWidth: '2px' }" />
      <text v-for="(t, i) in n.label" :key="i" :x="n.x" :y="n.y + 5 + (i - (n.label.length - 1) / 2) * 16"
        :style="{ fontSize: '13px', fontWeight: 600, textAnchor: 'middle', fill: n.hot ? 'white' : '#333', fontFamily: 'Inter, sans-serif' }">{{ t }}</text>
    </g>
  </svg>
</template>
