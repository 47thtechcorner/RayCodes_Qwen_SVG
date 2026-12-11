<div align="center">
  <a href="https://youtu.be/hKupHv8Cj2Y">
    <img src="https://img.youtube.com/vi/hKupHv8Cj2Y/0.jpg" alt="Qwen AI Just Changed SVG Forever! Build Animated AI Graphics Locally">
  </a>
  <h3>📺 <a href="https://youtu.be/hKupHv8Cj2Y">Watch the full tutorial on YouTube</a></h3>
</div>

# Qwen-SVG Local Multimodal Lab

[![Architecture](https://img.shields.io/badge/Architecture-Qwen--SVG%20Pure%20Code-6D5EF5)](https://github.com/QwenLM/Qwen-SVG)
[![Runtime](https://img.shields.io/badge/Runtime-Ollama%20%2B%20Python-2DD4BF)](https://ollama.com/)
[![Base Model](https://img.shields.io/badge/Local%20Model-Qwen2.5--Coder%203B-FFD400)](https://ollama.com/library/qwen2.5-coder)
[![Footprint](https://img.shields.io/badge/Footprint-~1.9%20GB%20GGUF-1E293B)](#installation--setup)

> **A local, browser-playable multimodal lab inspired by Alibaba's Qwen-SVG research—unifying editable vector graphics, keyframe animation, live typography, and pure-code sound synthesis inside single-file SVGs.**

---

## 📊 Production Test Workflows

| Workflow | Capability Tested | Input Artifact | Expected Deliverable |
| --- | --- | --- | --- |
| Pure-Code Sound Maker | Turns written melody notes into playable browser sound | Plain English three-note musical chime request | Self-playing vector card plus matching sound wave chart |
| One-File Animated Story | Combines art, motion, captions, and sound together | Simple night coding studio story with passing bus | Detailed animated graphic file with captions and click sound |
| Live Sound & Art Editor | Lets users tweak colors, words, and sound live | Plain request for split-screen scene and code viewer | Interactive browser studio with part tabs and live code |

---

## Installation & Setup

### Step 1: Setup Environment, Pull Model & Register Runtime (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install ollama numpy matplotlib

ollama pull qwen2.5-coder:3b
ollama create qwen-svg-lab -f Modelfile
```

### Step 2: Run Production Pipeline

```powershell
python main.py
```

---

## Practical Use Cases

- 🎨 **Editable Motion Graphics**: Generate vector scenes with clean grouped layers so designers can recolor or reposition individual parts without re-rendering.
- 🔊 **Zero-Asset Browser Sound**: Embed lightweight chimes, alerts, and sound effects directly inside SVG files with no external audio folders.
- 🎬 **Self-Contained Explainers**: Package character art, smooth CSS motion, and synchronized captions in one portable file that opens in any browser.
- ✍️ **Live Multilingual Typography**: Keep text elements editable for instant language swaps while preserving crisp vector styling.
- 🧩 **Interactive Audio Prototyping**: Tweak individual frequency bins and gain offsets in real time to hear immediate acoustic changes.

---

## Future Feature Roadmap

- 🎙️ **Official Qwen-SVG Weights Integration**: Swap in native Qwen-SVG checkpoints once Alibaba releases public model weights.
- 🖌️ **Stroke-Order Calligraphy Builder**: Add automated ink-and-median path tracing for multilingual handwriting animations.
- 📷 **Photo-to-Layer Vectorizer**: Pair edge-contour extraction with semantic grouping for one-click photo-to-SVG conversion.
- ⚡ **Web Worker Audio Offloading**: Move multi-second cosine synthesis to background browser threads for smooth real-time sliders.

---

**Keywords:** `qwen-svg`, `qwen ai`, `qwen4`, `unlimited svg`, `local ai animation`, `ai svg animation`, `qwen coder ollama`, `vector graphics ai`, `svg motion graphics`, `svg code generation`, `editable ai video`, `audio in svg`, `svg sound synthesis`, `pure code multimodal`

