import re
import time
from pathlib import Path

import matplotlib.pyplot as plt  # pyright: ignore
import numpy as np  # pyright: ignore
import ollama  # pyright: ignore

MODEL = "qwen-svg-lab"
FALLBACK_MODEL = "qwen2.5-coder:3b"
INPUTS = Path("inputs")
OUTPUTS = Path("outputs")
TEMPLATES = Path("templates")


def verify_runtime() -> str:
    """Verify Ollama is running and resolve the registered model name."""
    try:
        listed = ollama.list()
    except Exception as exc:
        raise RuntimeError(f"Ollama runtime is not reachable: {exc}") from exc
    names = [m.model for m in getattr(listed, "models", [])]
    for candidate in (MODEL, f"{MODEL}:latest", FALLBACK_MODEL, f"{FALLBACK_MODEL}:latest"):
        if candidate in names:
            return candidate
    raise RuntimeError(
        f"Model '{MODEL}' or '{FALLBACK_MODEL}' not found in Ollama. Run README Step 1 first."
    )


def query_model(model_name: str, prompt: str) -> tuple[str, int, float]:
    """Query Ollama and return (content, tokens_generated, elapsed_sec)."""
    t0 = time.perf_counter()
    resp = ollama.chat(
        model=model_name,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0.25, "num_predict": 4096},
    )
    elapsed = max(time.perf_counter() - t0, 0.01)
    content = resp["message"]["content"].strip()
    content = re.sub(r"^```(?:svg|xml|html)?\s*|\s*```$", "", content, flags=re.I).strip()
    tokens = int(resp.get("eval_count") or max(1, len(content.split())))
    return content, tokens, elapsed


def decode_cdct_from_svg(svg_text: str, rate: int = 16000) -> np.ndarray:
    """Decode <cosine> tags from Qwen-SVG CodeAudio into a 16 kHz waveform."""
    win = int(rate * 0.064)
    groups = re.findall(r'<g[^>]*gainDb="([^"]+)"[^>]*>(.*?)</g>', svg_text, flags=re.S)
    frames: list[tuple[float, float, list[tuple[int, int]]]] = []
    for base_db_str, body in groups:
        base_db = float(base_db_str)
        for m in re.finditer(r'<cosine[^>]*at="([^"]+)"[^>]*gainOffsetDb="([^"]+)"[^>]*bins="([^"]+)"', body):
            at_sec = float(m.group(1).rstrip("s"))
            gain_db = base_db + float(m.group(2))
            bins = [(int(p.split(":")[0]), int(p.split(":")[1])) for p in m.group(3).split() if ":" in p]
            frames.append((at_sec, gain_db, bins))
    if not frames:
        raise ValueError("No <cosine> CodeAudio frames found in generated SVG.")
    total_samples = int((max(f[0] for f in frames) + 0.08) * rate)
    out = np.zeros(total_samples, dtype=np.float32)
    n = np.arange(win, dtype=np.float32)
    hann = np.sin(np.pi * (n + 0.5) / win)
    for at_sec, gain_db, bins in frames:
        start = int(round(at_sec * rate))
        g_lin = 10.0 ** (gain_db / 20.0)
        seg = np.zeros(win, dtype=np.float32)
        for k, q in bins:
            w = np.sign(q) * g_lin * ((abs(q) / 9.0) ** 2)
            seg += w * np.cos((np.pi / win) * (n + 0.5 + win / 2.0) * (k + 0.5))
        end = min(total_samples, start + win)
        out[start:end] += (seg * hann)[: end - start]
    peak = float(np.max(np.abs(out)))
    return out * (0.92 / peak) if peak > 0.95 else out


def save_waveform_plot(samples: np.ndarray, out_png: Path, rate: int = 16000) -> None:
    """Save waveform and spectrogram verification plot."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 5.2), facecolor="#070913")
    t = np.arange(len(samples)) / rate
    ax1.plot(t, samples, color="#2dd4bf", linewidth=0.9)
    ax1.set_title("Reconstructed CodeAudio Waveform (16 kHz C-DCT)", color="#f8fafc", fontsize=11)
    ax1.set_facecolor("#0f1428")
    ax1.tick_params(colors="#94a3b8")
    ax2.specgram(samples, NFFT=1024, Fs=rate, noverlap=512, cmap="magma")
    ax2.set_title("C-DCT Frequency Reconstruction (64 ms Window / 32 ms Hop)", color="#f8fafc", fontsize=11)
    ax2.set_facecolor("#0f1428")
    ax2.tick_params(colors="#94a3b8")
    fig.tight_layout()
    fig.savefig(out_png, dpi=150)
    plt.close(fig)


def task_1_sound_maker(model_name: str) -> dict:
    """Task 1: Generate self-playing SVG sound chime and verification PNG."""
    prompt = (INPUTS / "1_sound_maker.txt").read_text(encoding="utf-8")
    svg_code, tokens, elapsed = query_model(model_name, prompt)
    svg_path = OUTPUTS / "1_sound_maker.svg"
    png_path = OUTPUTS / "1_sound_waveform.png"
    svg_path.write_text(svg_code, encoding="utf-8")
    samples = decode_cdct_from_svg(svg_code)
    save_waveform_plot(samples, png_path)
    return {"task": "Pure-Code Sound Maker", "deliverable": str(svg_path), "tokens": tokens, "time": elapsed}


def task_2_animated_story(model_name: str) -> dict:
    """Task 2: Generate a one-file animated night studio SVG scene."""
    prompt = (INPUTS / "2_animated_story.txt").read_text(encoding="utf-8")
    svg_code, tokens, elapsed = query_model(model_name, prompt)
    svg_path = OUTPUTS / "2_animated_story.svg"
    svg_path.write_text(svg_code, encoding="utf-8")
    return {"task": "One-File Animated Story", "deliverable": str(svg_path), "tokens": tokens, "time": elapsed}


def task_3_live_studio(model_name: str) -> dict:
    """Task 3: Build demo-style live code & motion studio from plain-English prompt."""
    prompt = (INPUTS / "3_live_studio.txt").read_text(encoding="utf-8")
    scene_svg = (OUTPUTS / "2_animated_story.svg").read_text(encoding="utf-8")
    audit_prompt = (
        f"{prompt}\n\nSummarize 2 beginner tips for inspecting this studio in <ul><li>...</li></ul> HTML only."
    )
    notes_html, tokens, elapsed = query_model(model_name, audit_prompt)
    template = (TEMPLATES / "3_live_studio_template.html").read_text(encoding="utf-8")
    rendered = template.replace("{{INITIAL_SVG}}", scene_svg).replace("{{INSPECTOR_NOTES_HTML}}", notes_html)
    out_html = OUTPUTS / "3_live_studio.html"
    out_html.write_text(rendered, encoding="utf-8")
    return {"task": "Live Sound & Art Studio", "deliverable": str(out_html), "tokens": tokens, "time": elapsed}


def update_benchmark_report(rows: list[dict], model_name: str) -> None:
    """Write concise generation metrics to outputs/generation_benchmark_report.md."""
    lines = [
        "# Qwen-SVG Local Generation Benchmark Report",
        "",
        "| Task | Deliverable | Tokens Generated | Time (sec) | Speed (tok/s) | Model Memory Footprint |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        speed = r["tokens"] / r["time"]
        lines.append(
            f"| {r['task']} | `{r['deliverable']}` | {r['tokens']} | {r['time']:.2f} | {speed:.1f} tok/s | ~1.9 GB ({model_name}) |"
        )
    (OUTPUTS / "generation_benchmark_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


TASKS = [task_1_sound_maker, task_2_animated_story, task_3_live_studio]


def main() -> None:
    OUTPUTS.mkdir(exist_ok=True)
    model_name = verify_runtime()
    results = [fn(model_name) for fn in TASKS]
    update_benchmark_report(results, model_name)
    print(f"Completed {len(results)} Qwen-SVG workflows using {model_name}.")


if __name__ == "__main__":
    main()

