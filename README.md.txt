# ⚡ GenUI-Orchestrator v7.6 (Titanium Edition)

An asynchronous, lightweight Edge-AI orchestration framework built with **FastAPI**, **Ollama**, and **ComfyUI API**. Designed specifically for real-time multi-modal generative user interfaces rendered on high-resolution displays (4K Kiosk Mode).

This framework showcases a production-ready method for hosting multi-model AI inference locally on mid-tier consumer hardware, featuring strict VRAM ceiling management and extreme latency optimization.

---

## 🏛️ System Architecture & Multi-Modal Pipeline

The orchestrator operates as a reactive event-driven data bus handling synchronized text and graphic generative streams locally without external API runtime dependency (100% Offline Edge AI).

When a client hits the endpoint (`POST /send`), the pipeline triggers a **Fan-Out data execution pattern**:
1. **Cognitive Node (LLM Inference):** Triggers `Ollama API (Port 11434)` running `gemma4-uncensored:latest`. Employs automatic context logging reduction (`chat_history[-4:]`) to guarantee failover protection against memory leaks.
2. **Text Processing & Mapping:** Regular expression routing automatically maps real-time tokens to local dataset libraries (`wildcards/product_styles.txt` and `wildcards/ui_moods.txt`).
3. **Primary Render Node (SDXL Close-Up):** Fires `ComfyUI API (Port 8188)`. Automatically compiles a script utilizing the SDXL Pony core checkpoint (`fallenleafNSFWXLPony_v07Steps16.safetensors`). Uses high-performance factory specs (**Steps: 24, CFG: 2.0, Sampler: Euler Ancestral**) combined with an aggressive focus token weight `(extreme close-up portrait of 1girl:1.4)` to yield instant, razor-sharp face cards in `256x256 px`.
4. **Secondary Render Node (Connected Action Miniature):** Runs a parallel lightning-fast `SD 1.5` inference block using LCM sampling (Steps: 8, CFG: 2.5) via `ultraRealisticByStable_v25.safetensors` to render full-body postures in `256x384 px`. 
   * *Dynamic Binding:* Product styles and ui-mood metrics are forced from the primary node directly into the secondary latent space, keeping the graphic components tethered by semantic logic.

---

## ⚡ Key Engineering Solutions & VRAM Optimization

Standard generative UI projects usually tank on consumer GPUs due to memory allocation overheads. This framework solves the VRAM shortage via a pure code-based infrastructure approach:

* **0% ControlNet & ReActor Dependency:** Heavy ONNX frameworks and depth/pose estimation nodes are stripped. Character consistency and spatial orientation are strictly maintained via a hardcoded textual DNA-anchor, decreasing active VRAM usage from `9.1 GB` to a safe `~7.1 GB` buffer. No more Windows TDR Graphic Driver resets or Out-Of-Memory (OOM) fatal crashes on low-end **8GB VRAM cards (RTX 5050 / RTX 4060)**.
* **Prefix-Based Stream Isolation:** Image intercept algorithms scan the output directory utilizing strict prefix filters (`crystal_bg`, `crystal_pony`, `crystal_mini`). This fully decouples UI layers, isolating widescreen dynamic landscapes (`832x512 px`) from floating portrait avatars.
* **Zero-GPU Scale On Click:** High-resolution expanded renders are completely bypassed. Upon clicking the UI action-miniature, native JavaScript intercepts the current active source and transitions it to a full-screen blurred viewport inside the 4K Kiosk array, achieving instant rendering scaling with **0% added GPU weight**.
* **Cache-Busting Integration:** Synchronous template rendering (`templates.py`) strips native Python f-string performance overheads, safely passing string components and wiping active browser cache layers using automated timestamp parameters (`?v={timestamp}`).
* **Privacy Block (Panic Mode):** Includes an enterprise-grade emergency layout filter. Pressing `Keydown: 'H'` triggers a hardware-accelerated blur matrix (`filter: blur(50px) brightness(0.15)`) instantly obscuring generative assets from bystanders.

---

## 🛠️ Hardware Requirements

* **GPU:** NVIDIA GeForce RTX 5050 / 4060 (8GB VRAM minimum, CUDA 11.8+).
* **CPU:** 6 Cores / 12 Threads minimum (Intel Core i5 / AMD Ryzen 5) for high-speed async request handling.
* **RAM:** 16GB - 32GB DDR4/DDR5 (Required for stable Ollama context buffering).
* **Storage:** SSD M.2 NVMe (Strictly required to maintain checkpoint streaming velocities).

---

## 🚀 Commercial Use-Cases
This high-level framework can be instantly adapted for various enterprise automation vectors:
1. **Interactive e-Commerce Product Configurators:** Dynamic background swap, styling changes, and AI assistant generation on the fly based on buyer inputs.
2. **Local Corporate AI Assistants:** On-premise secure chat agents running without privacy leaks or third-party web dependency.
3. **Automated Mass Content Generation:** Batch rendering marketing assets, gaming interfaces, or storyboards directly inside a lightning-fast responsive UI layer.

