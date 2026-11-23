<!--
  The lifecycle ring: the recurring figure of all four module decks.
  Same geometry as handout-src/lifecycle-ring.svg (Data at the top, clockwise),
  so the room sees one ring all workshop.

  Usage in any deck in slides/:
    <LifecycleRing />                                     plain ring
    <LifecycleRing :highlight="['Monitor', 'Feedback']" /> highlight stages (others dim)
    <LifecycleRing half="dev" />                          highlight the Development half
    <LifecycleRing active="Train" />                      one stage in solid red
    <LifecycleRing wall />                                mark the Package→Deploy handoff
    <LifecycleRing :notes="{ Data: 'data version', ... }" /> a short label outside each stage
    <LifecycleRing center="EuroSAT triage" :size="300" /> centre text and size in px
-->
<script setup lang="ts">
import { computed } from 'vue'

const props = withDefaults(defineProps<{
  size?: number
  highlight?: string[]
  half?: 'dev' | 'ops' | null
  active?: string | null
  wall?: boolean
  halves?: boolean
  notes?: Record<string, string> | null
  center?: string
}>(), {
  size: 320,
  highlight: () => [],
  half: null,
  active: null,
  wall: false,
  halves: true,
  notes: null,
  center: 'a loop, not a line',
})

const STAGES = ['Data', 'Experiment', 'Train', 'Evaluate', 'Package', 'Deploy', 'Monitor', 'Feedback']
const DEV = STAGES.slice(0, 4)
const OPS = STAGES.slice(4)

// Drawing space is fixed; the outer margin leaves room for halves arcs and notes.
const V = 400
const C = V / 2
const R = 120 // outer radius of the segments
const r = 68 // inner radius
const pad = computed(() => (props.notes ? 125 : props.halves ? 30 : 6))
const box = computed(() => `${-pad.value} ${-pad.value} ${V + 2 * pad.value} ${V + 2 * pad.value}`)

const P = (a: number, rad: number) => [C + rad * Math.cos((a * Math.PI) / 180), C + rad * Math.sin((a * Math.PI) / 180)]
const f = (n: number) => n.toFixed(1)

const lit = computed(() => {
  const s = new Set(props.highlight)
  if (props.half === 'dev') DEV.forEach(x => s.add(x))
  if (props.half === 'ops') OPS.forEach(x => s.add(x))
  if (props.active) s.add(props.active)
  return s
})
const anyLit = computed(() => lit.value.size > 0)

const segs = computed(() => STAGES.map((st, i) => {
  const a0 = -112.5 + i * 45 + 1
  const a1 = a0 + 43
  const [x0, y0] = P(a0, R); const [x1, y1] = P(a1, R); const [x2, y2] = P(a1, r); const [x3, y3] = P(a0, r)
  const mid = a0 + 21.5
  const [lx, ly] = P(mid, (R + r) / 2)
  const on = props.active === st
  const hi = lit.value.has(st)
  const fill = on ? 'var(--dtu, #990000)' : hi ? '#e2b3b3' : anyLit.value ? '#ece7e1' : '#e4dcd2'
  const ink = on ? '#fff' : hi ? '#5a0000' : anyLit.value ? '#a39d96' : '#333'
  // note placement: outside the ring, anchored away from the centre
  const [nx, ny] = P(mid, R + (props.halves ? 34 : 14))
  const cos = Math.cos((mid * Math.PI) / 180)
  const anchor = Math.abs(cos) < 0.3 ? 'middle' : cos > 0 ? 'start' : 'end'
  const nyAdj = Math.abs(cos) < 0.3 ? (ny < C ? -4 : 12) : 4
  return {
    st, fill, ink,
    d: `M${f(x0)},${f(y0)} A${R},${R} 0 0 1 ${f(x1)},${f(y1)} L${f(x2)},${f(y2)} A${r},${r} 0 0 0 ${f(x3)},${f(y3)} Z`,
    lx: f(lx), ly: f(ly + 4),
    note: props.notes?.[st], nx: f(nx), ny: f(ny + nyAdj), anchor,
    noteInk: anyLit.value && !hi ? '#b3aea8' : '#444',
  }
}))

// Outer arcs naming the two halves.
function arc(a0: number, a1: number, rad: number) {
  const [x0, y0] = P(a0, rad); const [x1, y1] = P(a1, rad)
  return `M${f(x0)},${f(y0)} A${rad},${rad} 0 0 1 ${f(x1)},${f(y1)}`
}
const halfArcs = computed(() => [
  { id: 'dev', label: 'Development', d: arc(-110, 66, R + 12), lx: P(-22, R + 24) },
  { id: 'ops', label: 'Operations', d: arc(70, 246, R + 12), lx: P(158, R + 24) },
])

// The Package→Deploy handoff ("wall of confusion") sits at angle 112.5.
const wallLine = computed(() => {
  const [x0, y0] = P(112.5, r - 10); const [x1, y1] = P(112.5, R + 22)
  const [tx, ty] = P(112.5, R + 34)
  return { x0: f(x0), y0: f(y0), x1: f(x1), y1: f(y1), tx: f(tx), ty: f(ty) }
})
</script>

<template>
  <!-- Styling goes through inline styles only: Slidev's UnoCSS attributify mode would
       turn presentation attributes such as font-size="14" into utility classes. -->
  <svg class="lifecycle-ring" :width="size" :height="size" :viewBox="box" role="img" aria-label="Lifecycle ring">
    <g v-if="halves">
      <path
        v-for="h in halfArcs" :key="h.id" :d="h.d"
        :style="{ fill: 'none', strokeWidth: '3px', strokeLinecap: 'round', stroke: half === h.id ? 'var(--dtu, #990000)' : '#cfc8c0' }"
      />
      <text
        v-for="h in halfArcs" :key="h.id + 't'" :x="h.lx[0]" :y="h.lx[1]"
        :style="{ fontSize: '13px', fontWeight: 600, letterSpacing: '1.2px', textAnchor: h.id === 'dev' ? 'start' : 'end', fill: half === h.id ? 'var(--dtu, #990000)' : '#9a948d' }"
      >{{ h.label.toUpperCase() }}</text>
    </g>
    <g v-for="s in segs" :key="s.st">
      <path :d="s.d" :style="{ fill: s.fill, stroke: '#fff', strokeWidth: '3px' }" />
      <text :x="s.lx" :y="s.ly" :style="{ fontSize: '14px', fontWeight: 600, textAnchor: 'middle', fill: s.ink }">{{ s.st }}</text>
      <text
        v-if="s.note" :x="s.nx" :y="s.ny" :style="{ fontSize: '13px', textAnchor: s.anchor, fill: s.noteInk }"
      >{{ s.note }}</text>
    </g>
    <line
      v-if="wall" :x1="wallLine.x0" :y1="wallLine.y0" :x2="wallLine.x1" :y2="wallLine.y1"
      :style="{ stroke: '#1d1d1f', strokeWidth: '4px', strokeDasharray: '6 4' }"
    />
    <text :x="C" :y="C - 2" :style="{ fontSize: '30px', textAnchor: 'middle', fill: '#bbb' }">↻</text>
    <text :x="C" :y="C + 20" :style="{ fontSize: '12px', textAnchor: 'middle', fill: '#888' }">{{ center }}</text>
  </svg>
</template>

<style scoped>
.lifecycle-ring { display: block; overflow: visible; }
.lifecycle-ring text { font-family: Inter, sans-serif; }
</style>
