# Call-Graph HTML Template

A single self-contained HTML file with two d3 force-directed collaborator graphs: new code on top expanded, old code below collapsed. Each graph lives in its own collapsible details/summary block. The new graph is what the reviewer cares about first, so it opens by default; the old graph is there for comparison and starts collapsed.

## How To Use

1. Trace collaborators from source. Old graph from the parent commit, new graph from HEAD. Scope to the review question, not the whole codebase.
2. Fill the two data blocks (OLD_DATA and NEW_DATA) with nodes and links.
3. Write the whole thing to `<report_dir>/call-graph.html`.

## Node And Link Shape

- Node: `{id:"methodName", zone:"entry|c2c|s2c|shared|util|ext", cls:"OwningClass"}`. Zones are illustrative; name them for the paths in the change under review. `cls` is the class or service the method belongs to; it is optional but should be set for every node so the "class names" toggle is useful.
- Link: `{s:"caller", t:"callee", l:"branch condition"}`. The `l` label is optional; use it where the branch matters.
- Call-order numbers are computed automatically and shown on the edges, not the nodes. Each source node numbers its own outgoing edges 1,2,3... in the order they appear in the links array, restarting at 1 for every source. So list a node's outgoing links in the order the code calls them; the number then reads as "this is the Nth thing this node calls". Do not hand-number ids or edge labels.

## Controls (per graph)

Each graph gets its own instance of: search/isolate, reheat, freeze, external toggle, utility toggle, edge-label toggle, class-name toggle, link-distance and charge sliders. Click a node to isolate neighbours; double-click to unpin.

- freeze is unchecked by default so the layout keeps settling; tick it to pin the current positions.
- class names is unchecked by default; tick it to show each method's owning class on a second line under the node label.

## Full File Skeleton

Everything below goes in one file. The render function is called once per section with its own data and its own root element, so the two graphs are independent.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Call graph - old vs new</title>
<script src="https://cdn.jsdelivr.net/npm/d3@7"></script>
<style>
  :root { color-scheme: light dark; }
  body { margin: 0; font-family: -apple-system, Segoe UI, Roboto, sans-serif; background: #fafafa; color: #111; }
  details { border-bottom: 3px solid #ddd; }
  summary { padding: 10px 16px; font-size: 15px; font-weight: 600; cursor: pointer; background: #fff; position: sticky; top: 0; z-index: 10; }
  .controls { font-size: 12px; display: flex; gap: 14px; align-items: center; flex-wrap: wrap; padding: 6px 16px; background: #fff; }
  .controls label { display: flex; gap: 4px; align-items: center; }
  .legend { display: flex; gap: 12px; font-size: 12px; padding: 4px 16px 8px; flex-wrap: wrap; }
  .legend span { display: inline-flex; gap: 5px; align-items: center; }
  .swatch { width: 12px; height: 12px; border-radius: 3px; display: inline-block; }
  .graph { width: 100vw; height: 70vh; display: block; cursor: grab; }
  .link { stroke: #999; stroke-opacity: 0.5; }
  .link.highlight { stroke: #e4572e; stroke-opacity: 1; stroke-width: 2px; }
  .edgelabel { font-size: 9px; fill: #666; pointer-events: none; }
  .node circle { stroke: #fff; stroke-width: 1.5px; cursor: grab; }
  .node text { font-size: 10px; fill: #111; pointer-events: none; paint-order: stroke; stroke: #fafafa; stroke-width: 3px; stroke-linejoin: round; }
  .node text.cls { font-size: 8px; fill: #666; }
  .node.faded { opacity: 0.15; }
  .link.faded { opacity: 0.05; }
  .node.found circle { stroke: #e4572e; stroke-width: 4px; }
  button { font-size: 12px; padding: 3px 8px; }
</style>
</head>
<body>

<details id="sec-new" open>
  <summary>NEW code - collaborator graph (HEAD)</summary>
  <div class="controls" data-for="new">
    <input type="search" class="search" list="ml-new" placeholder="find a method..." style="font-size:12px;padding:3px 6px;min-width:220px" />
    <datalist id="ml-new"></datalist>
    <button class="reheat">Reheat</button>
    <label><input type="checkbox" class="freeze" /> freeze</label>
    <label><input type="checkbox" class="showExternal" checked /> external</label>
    <label><input type="checkbox" class="showUtils" checked /> utilities</label>
    <label><input type="checkbox" class="showLabels" checked /> edge labels</label>
    <label><input type="checkbox" class="showClasses" /> class names</label>
    <label>dist <input type="range" class="dist" min="40" max="240" value="110" /></label>
    <label>charge <input type="range" class="charge" min="-1200" max="-100" value="-450" /></label>
  </div>
  <div class="legend">
    <span><i class="swatch" style="background:#4c78a8"></i> entry</span>
    <span><i class="swatch" style="background:#f58518"></i> zone A</span>
    <span><i class="swatch" style="background:#54a24b"></i> zone B</span>
    <span><i class="swatch" style="background:#b279a2"></i> shared</span>
    <span><i class="swatch" style="background:#9c9c9c"></i> utility</span>
    <span><i class="swatch" style="background:#e45756"></i> external</span>
  </div>
  <svg class="graph" data-for="new"></svg>
</details>

<details id="sec-old">
  <summary>OLD code - collaborator graph (parent commit)</summary>
  <div class="controls" data-for="old">
    <input type="search" class="search" list="ml-old" placeholder="find a method..." style="font-size:12px;padding:3px 6px;min-width:220px" />
    <datalist id="ml-old"></datalist>
    <button class="reheat">Reheat</button>
    <label><input type="checkbox" class="freeze" /> freeze</label>
    <label><input type="checkbox" class="showExternal" checked /> external</label>
    <label><input type="checkbox" class="showUtils" checked /> utilities</label>
    <label><input type="checkbox" class="showLabels" checked /> edge labels</label>
    <label><input type="checkbox" class="showClasses" /> class names</label>
    <label>dist <input type="range" class="dist" min="40" max="240" value="110" /></label>
    <label>charge <input type="range" class="charge" min="-1200" max="-100" value="-450" /></label>
  </div>
  <div class="legend">
    <span><i class="swatch" style="background:#4c78a8"></i> entry</span>
    <span><i class="swatch" style="background:#f58518"></i> zone A</span>
    <span><i class="swatch" style="background:#54a24b"></i> zone B</span>
    <span><i class="swatch" style="background:#b279a2"></i> shared</span>
    <span><i class="swatch" style="background:#9c9c9c"></i> utility</span>
    <span><i class="swatch" style="background:#e45756"></i> external</span>
  </div>
  <svg class="graph" data-for="old"></svg>
</details>

<script>
const ZONE = { entry:"#4c78a8", c2c:"#f58518", s2c:"#54a24b", shared:"#b279a2", util:"#9c9c9c", ext:"#e45756" };

// Per-source call order: number each node's outgoing edges 1,2,3... in the order
// they appear in the links array (i.e. the order the source calls them). The number
// is prefixed onto the edge label, so ordering restarts at 1 for every source node.
function numberOutgoingEdges(links) {
  const perSource = new Map();
  links.forEach(l => {
    const n = (perSource.get(l.s) || 0) + 1;
    perSource.set(l.s, n);
    l.callIndex = n;
  });
}

// ---- OLD_DATA: fill from the parent commit ----
const OLD_NODES = [
  {id:"entryMethod", zone:"entry"},
  // ...
];
const OLD_LINKS = [
  // {s:"entryMethod", t:"someCallee", l:"condition"},
];

// ---- NEW_DATA: fill from HEAD ----
const NEW_NODES = [
  {id:"entryMethod", zone:"entry"},
  // ...
];
const NEW_LINKS = [
  // {s:"entryMethod", t:"someCallee", l:"condition"},
];

function renderGraph(sectionId, allNodes, allLinks, datalistId) {
  const root = document.getElementById(sectionId);
  const svg = d3.select(root).select("svg.graph");
  const ctrl = root.querySelector(".controls");
  const get = cls => ctrl.querySelector("." + cls);
  let W = svg.node().clientWidth, H = svg.node().clientHeight, sim;

  const g = svg.append("g");
  const zoom = d3.zoom().scaleExtent([0.2, 4]).on("zoom", e => g.attr("transform", e.transform));
  svg.call(zoom);

  const dl = document.getElementById(datalistId);
  allNodes.forEach(n => { const o = document.createElement("option"); o.value = n.id; dl.appendChild(o); });

  // Per-source call order (option A): number each node's outgoing edges from 1.
  numberOutgoingEdges(allLinks);

  let nodeSel, linkSel, labelSel;

  function build() {
    g.selectAll("*").remove();
    const showExt = get("showExternal").checked, showUtil = get("showUtils").checked;
    const nodes = allNodes.filter(n => (showExt || n.zone !== "ext") && (showUtil || n.zone !== "util"));
    const ids = new Set(nodes.map(n => n.id));
    const links = allLinks.filter(l => ids.has(l.s) && ids.has(l.t)).map(l => ({...l, source:l.s, target:l.t}));

    const defs = g.append("defs");
    defs.append("marker").attr("id", sectionId + "-arrow").attr("viewBox","0 -5 10 10")
      .attr("refX",10).attr("refY",0).attr("markerWidth",6).attr("markerHeight",6).attr("orient","auto")
      .append("path").attr("d","M0,-5L10,0L0,5").attr("fill","#999");

    linkSel = g.append("g").selectAll("line").data(links).join("line")
      .attr("class","link").attr("marker-end",`url(#${sectionId}-arrow)`);
    labelSel = g.append("g").selectAll("text").data(links).join("text")
      .attr("class","edgelabel").text(d => d.callIndex ? (d.l ? d.callIndex + ". " + d.l : String(d.callIndex)) : (d.l || ""));
    labelSel.style("display", get("showLabels").checked ? null : "none");

    nodeSel = g.append("g").selectAll("g").data(nodes).join("g").attr("class","node").call(drag());
    nodeSel.append("circle").attr("r", d => { d.r = d.zone==="entry"?14:d.zone==="ext"?9:11; return d.r; })
      .attr("fill", d => ZONE[d.zone] || "#888");
    const showCls = get("showClasses").checked;
    nodeSel.append("text").attr("x",14).attr("dy", d => (showCls && d.cls) ? "-0.1em" : "0.32em").text(d => d.id);
    nodeSel.append("text").attr("class","cls").attr("x",14).attr("dy","1.0em")
      .style("display", showCls ? null : "none").text(d => d.cls || "");
    nodeSel.on("click", (e,d) => { e.stopPropagation(); isolate(d); });

    sim = d3.forceSimulation(nodes)
      .force("link", d3.forceLink(links).id(d=>d.id).distance(+get("dist").value))
      .force("charge", d3.forceManyBody().strength(+get("charge").value))
      .force("center", d3.forceCenter(W/2, H/2))
      .force("collide", d3.forceCollide(28))
      .on("tick", ticked);
    sim.on("end", () => { if (get("freeze").checked) sim.stop(); });
  }

  function ticked() {
    linkSel.each(function(d){
      const dx=d.target.x-d.source.x, dy=d.target.y-d.source.y, len=Math.hypot(dx,dy)||1;
      const ux=dx/len, uy=dy/len, pad=(d.target.r||10)+8, srcPad=(d.source.r||10);
      d3.select(this).attr("x1",d.source.x+ux*srcPad).attr("y1",d.source.y+uy*srcPad)
        .attr("x2",d.target.x-ux*pad).attr("y2",d.target.y-uy*pad);
    });
    labelSel.attr("x",d=>(d.source.x+d.target.x)/2).attr("y",d=>(d.source.y+d.target.y)/2);
    nodeSel.attr("transform", d=>`translate(${d.x},${d.y})`);
  }

  function isolate(d) {
    const keep = new Set([d.id]);
    linkSel.each(function(l){ if(l.source.id===d.id) keep.add(l.target.id); if(l.target.id===d.id) keep.add(l.source.id); });
    nodeSel.classed("faded", n => !keep.has(n.id));
    linkSel.classed("faded", l => !(l.source.id===d.id || l.target.id===d.id))
           .classed("highlight", l => l.source.id===d.id || l.target.id===d.id);
  }
  svg.on("click", e => { if(e.target.tagName==="svg"){ nodeSel.classed("faded",false); linkSel.classed("faded",false).classed("highlight",false); }});

  function isFrozen() { return get("freeze").checked; }
  function drag() {
    return d3.drag()
      .on("start",(e,d)=>{ if(isFrozen()){d.fx=d.x;d.fy=d.y;return;} if(!e.active) sim.alphaTarget(0.3).restart(); d.fx=d.x;d.fy=d.y; })
      .on("drag",function(e,d){ d.fx=e.x;d.fy=e.y; if(isFrozen()){ d.x=e.x;d.y=e.y; d3.select(this).attr("transform",`translate(${d.x},${d.y})`); ticked(); } })
      .on("end",(e,d)=>{ if(!isFrozen() && !e.active) sim.alphaTarget(0); });
  }
  g.on("dblclick",(e)=>{ const el=e.target.closest(".node"); if(el){ const d=d3.select(el).datum(); d.fx=null; d.fy=null; sim.alpha(0.3).restart(); }});
  svg.on("dblclick.zoom", null);

  function focusNode(term) {
    const t=(term||"").trim().toLowerCase();
    nodeSel.classed("found", false);
    if(!t){ nodeSel.classed("faded",false); linkSel.classed("faded",false).classed("highlight",false); return; }
    const matches = nodeSel.data().filter(n => n.id.toLowerCase().includes(t));
    const target = matches.find(n => n.id.toLowerCase()===t) || matches[0];
    if(!target) return;
    isolate(target);
    nodeSel.filter(n => n.id===target.id).classed("found", true);
    const scale=1.2, tx=W/2-target.x*scale, ty=H/2-target.y*scale;
    svg.transition().duration(500).call(zoom.transform, d3.zoomIdentity.translate(tx,ty).scale(scale));
  }
  get("search").addEventListener("input", e => focusNode(e.target.value));

  get("reheat").onclick = () => { if(sim) sim.alpha(0.9).restart(); };
  get("freeze").onchange = e => { if(e.target.checked){ if(sim) sim.stop(); } else if(sim){ sim.alphaTarget(0).alpha(0.6).restart(); } };
  get("showExternal").onchange = build;
  get("showUtils").onchange = build;
  get("showLabels").onchange = e => labelSel.style("display", e.target.checked ? null : "none");
  get("showClasses").onchange = build;
  get("dist").oninput = e => { sim.force("link").distance(+e.target.value); sim.alpha(0.6).restart(); };
  get("charge").oninput = e => { sim.force("charge").strength(+e.target.value); sim.alpha(0.6).restart(); };

  // recompute size when the section is expanded (details starts open, but toggling needs a resize)
  root.addEventListener("toggle", () => { if(root.open){ W=svg.node().clientWidth; H=svg.node().clientHeight; if(sim) sim.force("center", d3.forceCenter(W/2,H/2)).alpha(0.4).restart(); } });

  build();
}

renderGraph("sec-new", NEW_NODES, NEW_LINKS, "ml-new");
renderGraph("sec-old", OLD_NODES, OLD_LINKS, "ml-old");
</script>
</body>
</html>
```

## Notes

- The two graphs share one ZONE palette and one render function; only the data and the section id differ.
- Each SVG uses its own arrow-marker id (sectionId-arrow) so the two graphs do not clash.
- details/summary gives native collapsing with no JS. The toggle listener only re-centres the force layout after a collapsed section is reopened.
