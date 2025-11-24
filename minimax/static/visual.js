const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
const menu = document.getElementById('context-menu');
const deleteButton = document.getElementById('delete-button');

const levels = ["MAX", "MIN", "MAX", "MIN", "MAX"];
const nodes = [];
let selectedNode = null;
let stepStack = [];
let currentStep = -1;

class Node {
    constructor(depth, parent = null) {
      this.x = 0;
      this.y = 0;
      this.depth = depth;
      this.value = null;
      this.children = [];
      this.parent = parent;
      this.radius = 12;
      this.highlight = false;
      this.pruned = false;  

    }
  
    isClicked(mx, my) {
      const dx = this.x - mx;
      const dy = this.y - my;
      return Math.sqrt(dx * dx + dy * dy) <= this.radius;
    }
    draw() {
        if (this.visiting) {
          ctx.save();
          ctx.beginPath();
          ctx.arc(this.x, this.y, this.radius + 4, 0, 2 * Math.PI);
          ctx.strokeStyle = "red";
          ctx.lineWidth = 3;
          ctx.stroke();
          ctx.restore();
        }
      
        // Viền chính (đen hoặc xám nhạt nếu bị cắt)
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.radius, 0, 2 * Math.PI);
        ctx.strokeStyle = this.pruned ? "#aaa" : "#000";
        ctx.lineWidth = 1;
        ctx.stroke();
      
        // Màu nền node
        ctx.fillStyle = this.pruned ? "#eee" : "white";
        ctx.fill();
      
        // Vẽ giá trị
        ctx.fillStyle = "#0000cc";
        ctx.font = "bold 14px Arial";
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText(this.value !== null ? this.value : '', this.x, this.y);
      }
      
      
      
  }
  
  function applyValuesToNodes(serverNode, clientNode) {
    if (serverNode.value !== undefined) {
      clientNode.value = serverNode.value;
    }
  
    clientNode.pruned = serverNode.pruned || false;
  
    if (serverNode.children && clientNode.children) {
      for (let i = 0; i < serverNode.children.length; i++) {
        applyValuesToNodes(serverNode.children[i], clientNode.children[i]);
      }
    }
  }
  
function layout(node, depth = 0) {
  const nodeSpacing = 50;

  if (node.children.length === 0) {
    node.width = node.radius * 2;
    return node.width;
  }

  let totalWidth = 0;
  for (const child of node.children) {
    const childWidth = layout(child, depth + 1);
    totalWidth += childWidth + nodeSpacing;
  }
  totalWidth -= nodeSpacing;
  node.width = totalWidth;

  let xOffset = node.x - totalWidth / 2;
  for (const child of node.children) {
    child.x = xOffset + child.width / 2;
    xOffset += child.width + nodeSpacing;
  }

  return totalWidth;
}

function updateAllPositions() {
  const levelHeight = canvas.height / (levels.length + 1);
  const root = nodes[0];

  layout(root);
  root.x = 0;

  function assignX(node) {
    if (node.children.length === 0) return;
    let xStart = node.x - node.width / 2;
    for (const child of node.children) {
      child.x = xStart + child.width / 2;
      xStart += child.width + 50;
      assignX(child);
    }
  }
  assignX(root);

  let minX = Infinity, maxX = -Infinity;
  for (const node of nodes) {
    if (node.x < minX) minX = node.x;
    if (node.x > maxX) maxX = node.x;
  }
  const totalWidth = maxX - minX;
  const padding = 50;
  let scale = 1;
  if (totalWidth + 2 * padding > canvas.width) {
    scale = (canvas.width - 2 * padding) / totalWidth;
  }
  const rootX = canvas.width / 2;
  const scaledRootX = root.x * scale;
  const shift = rootX - scaledRootX;
  for (const node of nodes) {
    node.x = node.x * scale + shift;
  }
  function assignY(node) {
    node.y = (node.depth + 1) * levelHeight;
    for (const child of node.children) {
      assignY(child);
    }
  }
  assignY(root);
}

function draw() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    const levelHeight = canvas.height / (levels.length + 1);
  
    for (let i = 0; i < levels.length; i++) {
      const y = (i + 1) * levelHeight;
      ctx.beginPath();
      ctx.moveTo(80, y);
      ctx.lineTo(canvas.width - 80, y);
      ctx.strokeStyle = "#aaa";
      ctx.stroke();
  
      ctx.fillStyle = "#ddd";
      ctx.font = "bold 18px Arial";
      ctx.textAlign = "left";
      ctx.fillText(levels[i], 20, y + 6);
      if (i === 0 || i === levels.length - 1) {
        ctx.textAlign = "right";
        ctx.fillText(levels[i], canvas.width - 20, y + 6);
      }
    }
  
    // Vẽ cạnh và X đỏ nếu bị cắt tỉa
    for (const node of nodes) {
      if (node.parent) {
        const dx = node.x - node.parent.x;
        const dy = node.y - node.parent.y;
        const dist = Math.sqrt(dx * dx + dy * dy);
        const offsetX = (dx * node.radius) / dist;
        const offsetY = (dy * node.radius) / dist;
  
        // Vẽ cạnh nối
        ctx.beginPath();
        ctx.moveTo(node.parent.x + offsetX, node.parent.y + offsetY);
        ctx.lineTo(node.x - offsetX, node.y - offsetY);
        ctx.strokeStyle = "#000";
        ctx.stroke();
  
        if (node.cutByPrune) {
          const midX = (node.parent.x + node.x) / 2;
          const midY = (node.parent.y + node.y) / 2;
          const size = 6;
          ctx.strokeStyle = "red";
          ctx.beginPath();
          ctx.moveTo(midX - size, midY - size);
          ctx.lineTo(midX + size, midY + size);
          ctx.moveTo(midX - size, midY + size);
          ctx.lineTo(midX + size, midY - size);
          ctx.stroke();
        }
      }
  
      // Vẽ node sau khi vẽ cạnh
      node.draw();
    }
  }
  

canvas.addEventListener("click", (e) => {
  menu.style.display = 'none';
  const rect = canvas.getBoundingClientRect();
  const mx = e.clientX - rect.left;
  const my = e.clientY - rect.top;
  selectedNode = null;
  for (const node of nodes) {
    if (node.isClicked(mx, my)) {
      selectedNode = node;
      break;
    }
  }
  if (selectedNode) {
    deleteButton.style.display = selectedNode.depth === 0 ? 'none' : 'block';
    menu.style.left = `${e.pageX}px`;
    menu.style.top = `${e.pageY}px`;
    menu.style.display = 'block';
  }
});

document.body.addEventListener("click", (e) => {
  if (!menu.contains(e.target) && e.target !== canvas) {
    menu.style.display = 'none';
  }
});

function addChild() {
  if (!selectedNode) return;
  if (selectedNode.depth + 1 >= levels.length) return;
  const depth = selectedNode.depth + 1;
  const newChild = new Node(depth, selectedNode);
  selectedNode.children.push(newChild);
  nodes.push(newChild);
  updateAllPositions();
  draw();
  menu.style.display = 'none';
}

function editValue() {
  if (!selectedNode) return;
  const input = prompt("Enter value:", selectedNode.value ?? '');
  if (input !== null) {
    selectedNode.value = input;
    draw();
  }
  menu.style.display = 'none';
}

function deleteNode() {
  if (!selectedNode || selectedNode.depth === 0) return;
  if (selectedNode.children.length > 0) {
    alert("Please delete child nodes first.");
    return;
  }
  const index = nodes.indexOf(selectedNode);
  if (index > -1) nodes.splice(index, 1);
  const parent = selectedNode.parent;
  if (parent) {
    const childIndex = parent.children.indexOf(selectedNode);
    if (childIndex > -1) parent.children.splice(childIndex, 1);
  }
  selectedNode = null;
  updateAllPositions();
  draw();
  menu.style.display = 'none';
}

function setMode(mode) {
    document.getElementById("edit-controls").style.display = mode === 'edit' ? 'block' : 'none';
    document.getElementById("execute-controls").style.display = mode === 'execute' ? 'block' : 'none';
    document.getElementById("algo-buttons").style.display = mode === 'execute' ? 'block' : 'none';
  
    // 👇 Khi nhấn HELP thì show popup
    if (mode === 'help') {
      document.getElementById("help-modal").style.display = 'block';
    } else {
      document.getElementById("help-modal").style.display = 'none';
    }
  }
  
  function closeHelp() {
    document.getElementById("help-modal").style.display = 'none';
  }
  
function cleanValues() {
  nodes.forEach(n => n.value = null);
  draw();
}

function deleteAll() {
  nodes.length = 0;
  const root = new Node(0);
  nodes.push(root);
  updateAllPositions();
  draw();
}

function generateExample() {
    deleteAll();
    const root = nodes[0];
  
    for (let i = 0; i < 3; i++) {
      const child = new Node(1, root);
      root.children.push(child);
      nodes.push(child);
  
      for (let j = 0; j < 2; j++) {
        const grandchild = new Node(2, child);
        child.children.push(grandchild);
        nodes.push(grandchild);
  
        for (let k = 0; k < 2; k++) {
          const leaf = new Node(3, grandchild);
          leaf.value = Math.floor(Math.random() * 20) + 1;
          leaf.isExampleLeaf = true; 
          grandchild.children.push(leaf);
          nodes.push(leaf);
        }
      }
    }
  
    updateAllPositions();
    draw();
  }
  
  function resetTreeState() {
    for (const node of nodes) {
      const isLeaf = node.children.length === 0;
      const isExampleLeaf = node.isExampleLeaf === true;
  
      if (!isExampleLeaf && isLeaf === false) {
        node.value = null;
      }
  
      node.highlight = false;
      node.visiting = false;
      node.pruned = false;
          node.cutByPrune = false;  

    }
  
    stepStack = [];
    currentStep = -1;
    draw();
  }
  
function selectAlgorithm() {
  const algo = document.getElementById("algorithmSelect").value;
  document.getElementById("algo-buttons").style.display = algo ? 'block' : 'none';

}

function buildTreeFromNodes() {
  const root = nodes[0];
  function toTree(node) {
    const obj = {
      type: getNodeType(node.depth),
      ...(node.value !== null ? { value: parseFloat(node.value) } : {})
    };
    if (node.children.length > 0) {
      obj.children = node.children.map(toTree);
    }
    return obj;
  }
  return toTree(root);
  
}

function getNodeType(depth) {
  return levels[depth % levels.length];
}

function applyValuesToNodes(serverNode, clientNode) {
  if (serverNode.value !== undefined) {
    clientNode.value = serverNode.value;
  }
  if (serverNode.children && clientNode.children) {
    for (let i = 0; i < serverNode.children.length; i++) {
      applyValuesToNodes(serverNode.children[i], clientNode.children[i]);
    }
  }
}

function stepBack() {
  if (currentStep >= 0) {
    const { node } = stepStack[currentStep];
    node.value = null;
    currentStep--;
    draw();
  } else {
    alert("At the beginning.");
  }
}
function stepForward() {
    if (currentStep + 1 < stepStack.length) {
      // Tắt node cũ
      if (currentStep >= 0) {
        stepStack[currentStep].node.visiting = false;
      }
  
      // Tăng bước
      currentStep++;
  
      const { node, value } = stepStack[currentStep];
  
      // Bật đỏ node hiện tại
      node.visiting = true;
  
      // Nếu node được tính ra giá trị thì gán
      if (value !== null) {
        node.value = value;
        node.highlight = true; // nếu bạn vẫn muốn hiển thị xanh
      }
  
      draw();
    } else {
      alert("End of steps.");
    }
  }
  
  
  function minimaxStep(node, steps = []) {
    // 👇 Thêm bước: node đang được xét
    steps.push({ node, value: null });
  
    if (node.children.length === 0 && node.value !== null) {
      const val = parseFloat(node.value);
      steps.push({ node, value: val });
      return val;
    }
  
    const isMax = getNodeType(node.depth) === "MAX";
    let best = isMax ? -Infinity : Infinity;
  
    for (const child of node.children) {
      const val = minimaxStep(child, steps);
      best = isMax ? Math.max(best, val) : Math.min(best, val);
    }
  
    // 👇 Sau khi tính xong, push kết quả
    steps.push({ node, value: best });
    return best;
  }
  
  function startTraversal() {
    const algo = document.getElementById("algorithmSelect").value;
    if (!algo) {
      alert("⚠️ Vui lòng chọn thuật toán trước khi chạy!");
      return;
    }
    resetTreeState(); 
  
    for (const node of nodes) {
      node.visiting = false;
      node.highlight = false;
    }
  
    stepStack = [];
    currentStep = -1;
  
    if (algo === "minimax") {
      minimaxStep(nodes[0], stepStack);
    } else if (algo === "alphabeta") {
      alphabetaStep(nodes[0], stepStack); 
    }
  
    draw();
  }
  function markPrunedSubtree(node) {
    node.cutByPrune = true;  
    for (const child of node.children) {
      markPrunedSubtree(child);
    }
  }
  
  function alphabetaStep(node, steps = [], alpha = -Infinity, beta = Infinity) {
    steps.push({ node, value: null });
  
    if (node.children.length === 0 && node.value !== null) {
      const val = parseFloat(node.value);
      steps.push({ node, value: val });
      return val;
    }
  
    const isMax = getNodeType(node.depth) === "MAX";
    let best = isMax ? -Infinity : Infinity;
  
    for (let i = 0; i < node.children.length; i++) {
      const child = node.children[i];
      const val = alphabetaStep(child, steps, alpha, beta);
  
      if (isMax) {
        best = Math.max(best, val);
        alpha = Math.max(alpha, best);
      } else {
        best = Math.min(best, val);
        beta = Math.min(beta, best);
      }
  
      // 👇 Nếu cắt tỉa xảy ra
      if (beta <= alpha) {
        for (let j = i + 1; j < node.children.length; j++) {
          markPrunedSubtree(node.children[j]);
        }
        break;
      }
    }
  
    steps.push({ node, value: best });
    return best;
  }
  
  async function evaluateBackend() {
    const algo = document.getElementById("algorithmSelect").value;
  
    // 🔒 Nếu chưa chọn thuật toán thì cảnh báo và dừng
    if (!algo) {
      alert("Vui lòng chọn thuật toán trước khi chạy!");
      return;
    }
  
    const tree = buildTreeFromNodes();
  
    const response = await fetch("/api/evaluate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ tree, algo }),
    });
  
    const result = await response.json();
    applyValuesToNodes(result.tree, nodes[0]);
    draw();
  }
  
  async function runFull() {
    const algo = document.getElementById("algorithmSelect").value;
    if (!algo) {
      alert("⚠️ Vui lòng chọn thuật toán trước khi chạy!");
      return;
    }
  
    resetTreeState();
  
    const tree = buildTreeFromNodes();
  
    const response = await fetch("/api/evaluate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ tree, algo }),
    });
  
    const result = await response.json();
  
    applyValuesToNodes(result.tree, nodes[0]);
    draw();
  }
  
  
function deleteAll() {
    nodes.length = 0;
    const root = new Node(0);
    nodes.push(root);
    updateAllPositions();
    draw();
  }
  
window.onload = () => {
  const root = new Node(0);
  nodes.push(root);
  updateAllPositions();
  draw();
};
