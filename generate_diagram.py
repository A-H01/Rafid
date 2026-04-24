import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(1, 1, figsize=(20, 24))
ax.set_xlim(0, 20)
ax.set_ylim(0, 24)
ax.axis('off')
fig.patch.set_facecolor('#0f1117')
ax.set_facecolor('#0f1117')

# ── helpers ──────────────────────────────────────────────────────────────────

def box(ax, x, y, w, h, label, sublabel="", color="#1e2130", text_color="white",
        border_color="#4a90d9", fontsize=11, subfontsize=9, radius=0.3):
    rect = FancyBboxPatch((x, y), w, h,
                          boxstyle=f"round,pad=0.05,rounding_size={radius}",
                          facecolor=color, edgecolor=border_color, linewidth=2, zorder=3)
    ax.add_patch(rect)
    cy = y + h / 2
    if sublabel:
        ax.text(x + w/2, cy + 0.18, label, ha='center', va='center',
                color=text_color, fontsize=fontsize, fontweight='bold', zorder=4)
        ax.text(x + w/2, cy - 0.28, sublabel, ha='center', va='center',
                color='#aaaacc', fontsize=subfontsize, zorder=4, style='italic')
    else:
        ax.text(x + w/2, cy, label, ha='center', va='center',
                color=text_color, fontsize=fontsize, fontweight='bold', zorder=4)

def arrow(ax, x1, y1, x2, y2, color="#4a90d9", lw=2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw), zorder=5)

def dashed_arrow(ax, x1, y1, x2, y2, color="#888888", lw=1.5):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                linestyle="dashed", connectionstyle="arc3,rad=0.0"), zorder=5)

def section_label(ax, x, y, text, color="#4a90d9"):
    ax.text(x, y, text, color=color, fontsize=13, fontweight='bold', zorder=4,
            bbox=dict(facecolor='#1a1f2e', edgecolor=color, boxstyle='round,pad=0.3', linewidth=1.5))

def section_rect(ax, x, y, w, h, color, alpha=0.08):
    r = FancyBboxPatch((x, y), w, h,
                       boxstyle="round,pad=0.1,rounding_size=0.4",
                       facecolor=color, edgecolor=color, linewidth=1,
                       alpha=alpha, zorder=1)
    ax.add_patch(r)

# ── Title ─────────────────────────────────────────────────────────────────────
ax.text(10, 23.4, "Rafid (رافِد) — Multi-Agent Arabic Essay Grading System",
        ha='center', va='center', color='white', fontsize=16, fontweight='bold', zorder=4)
ax.text(10, 23.0, "Architecture & Data Flow Diagram",
        ha='center', va='center', color='#aaaacc', fontsize=12, zorder=4)

# ═══════════════════════════════════════════════════════════════════════════════
# Row 1 — INPUT
# ═══════════════════════════════════════════════════════════════════════════════
section_rect(ax, 7.0, 21.5, 6.0, 1.1, "#4a90d9")
section_label(ax, 7.1, 22.35, "INPUT")
box(ax, 8.0, 21.6, 4.0, 0.85,
    "Student Essay + Metadata",
    "grade_level, task_type, raw_text",
    color="#1a2a4a", border_color="#4a90d9", fontsize=10)

arrow(ax, 10, 21.6, 10, 21.05)

# ═══════════════════════════════════════════════════════════════════════════════
# Row 2 — SHARED STATE
# ═══════════════════════════════════════════════════════════════════════════════
section_rect(ax, 1.0, 19.8, 18.0, 1.15, "#8b5cf6")
section_label(ax, 1.1, 20.72, "SHARED STATE — RafidGraphState (TypedDict)")
for i, (lbl, clr) in enumerate([
    ("raw_essay", "#3b1f6b"),
    ("normalized_essay\nlinguistic_features", "#3b1f6b"),
    ("rubric\ncurriculum_context", "#3b1f6b"),
    ("primary_scores\nprimary_total", "#3b1f6b"),
    ("critic_scores\ndisagreement_score", "#3b1f6b"),
    ("final_feedback\nnext_steps", "#3b1f6b"),
]):
    bx = 1.2 + i * 2.95
    box(ax, bx, 19.9, 2.7, 0.75, lbl, color=clr, border_color="#8b5cf6",
        fontsize=7.5, radius=0.2)

arrow(ax, 10, 19.9, 10, 19.25)

# ═══════════════════════════════════════════════════════════════════════════════
# Row 3 — 5-AGENT PIPELINE
# ═══════════════════════════════════════════════════════════════════════════════
section_rect(ax, 0.4, 14.5, 19.2, 4.6, "#22c55e")
section_label(ax, 0.5, 18.85, "5-AGENT PIPELINE  (LangGraph Orchestration)")

agents = [
    ("Agent 1\nPARSING",        "pyarabic (rule-based)\nNormalize diacritics\nArabizi conversion",   "#0f2e1a", "#22c55e", "No LLM"),
    ("Agent 2\nRUBRIC-LOADER",  "RAG → Qdrant query\nRetrieve curriculum\ncriteria",                  "#0f2a1a", "#22c55e", "gpt-4o"),
    ("Agent 3\nSCORING",        "Score each criterion\nRequire essay quotes\nStructured output",       "#0f2a1a", "#22c55e", "gpt-4o"),
    ("Agent 4\nCRITIC",         "Independent review\nBias detection\nDisagreement calc",               "#2a1a0f", "#f59e0b", "gpt-4o-mini\n(different model!)"),
    ("Agent 5\nFEEDBACK",       "Bloom's Taxonomy\nNo model answers\nNext steps",                     "#0f2a1a", "#22c55e", "gpt-4o"),
]

ax_positions = [0.7, 4.2, 7.7, 11.2, 14.7]
for i, (title, desc, bg, border, model) in enumerate(agents):
    bx = ax_positions[i]
    box(ax, bx, 16.5, 3.2, 2.2, title, desc, color=bg, border_color=border, fontsize=10, subfontsize=8)
    # model badge
    badge_color = "#7c3aed" if "mini" in model else "#1d4ed8"
    ax.text(bx + 1.6, 16.3, model, ha='center', va='center', color='#ffffff',
            fontsize=7, fontweight='bold', zorder=6,
            bbox=dict(facecolor=badge_color, edgecolor='none', boxstyle='round,pad=0.25'))
    # arrows between agents (not after last)
    if i < 4:
        arrow(ax, bx + 3.2, 17.6, ax_positions[i+1], 17.6, color="#22c55e", lw=2.5)

# Condition branch from Agent 4
ax.text(13.55, 15.7, "disagreement\n> 2.0", ha='center', color='#f59e0b', fontsize=8, zorder=6)
ax.text(13.55, 16.05, "▼", ha='center', color='#f59e0b', fontsize=10, zorder=6)
# Human review box
box(ax, 11.5, 14.6, 4.1, 0.85, "Human Review Queue",
    "auto-escalation path",
    color="#3b1010", border_color="#ef4444", fontsize=10)
arrow(ax, 12.8, 16.5, 13.55, 15.45, color="#ef4444", lw=2)

# State writes (dashed arrows from agents to state row)
state_x = [2.55, 5.5, 8.45, 11.4, 14.35]
for i, sx in enumerate(state_x):
    dashed_arrow(ax, ax_positions[i]+1.6, 16.5, sx+0.5, 20.65, color="#8b5cf6", lw=1)

arrow(ax, 10, 16.5, 10, 15.55)

# ═══════════════════════════════════════════════════════════════════════════════
# Row 4 — RAG LAYER (left) + OUTPUT (right)
# ═══════════════════════════════════════════════════════════════════════════════

# RAG Section
section_rect(ax, 0.4, 11.5, 8.8, 4.6, "#0ea5e9")
section_label(ax, 0.5, 15.85, "RAG LAYER")

box(ax, 0.7, 14.4, 2.7, 0.9,  "Curriculum Docs",   "PDF, DOCX files",  color="#0c2a3b", border_color="#0ea5e9", fontsize=9)
box(ax, 0.7, 13.1, 2.7, 0.9,  "Indexer",           "pypdf, python-docx",color="#0c2a3b", border_color="#0ea5e9", fontsize=9)
box(ax, 0.7, 11.8, 2.7, 0.9,  "BGE-M3 Embeddings", "multilingual 1024-dim",color="#0c2a3b", border_color="#0ea5e9", fontsize=9)
box(ax, 4.5, 13.0, 4.3, 1.5,  "Qdrant\nVector Store",":6333 REST  :6334 gRPC\nPersistent volume",
    color="#0c1f3b", border_color="#0ea5e9", fontsize=11, subfontsize=8.5)

arrow(ax, 2.05, 14.4, 2.05, 14.0, color="#0ea5e9")
arrow(ax, 2.05, 13.1, 2.05, 12.7, color="#0ea5e9")
arrow(ax, 3.4,  12.25, 4.5, 13.5, color="#0ea5e9")

# RAG ↔ Agent 2 (double-headed)
ax.annotate("", xy=(5.5, 16.5), xytext=(6.5, 14.5),
            arrowprops=dict(arrowstyle="<->", color="#0ea5e9", lw=2), zorder=5)
ax.text(5.2, 15.6, "semantic\nsearch", color="#0ea5e9", fontsize=8, ha='center', zorder=6)

# OUTPUT Section
section_rect(ax, 10.5, 11.5, 9.0, 4.6, "#f59e0b")
section_label(ax, 10.6, 15.85, "OUTPUT")

box(ax, 10.8, 14.3, 8.4, 1.7, "Final Report",
    "Scores per criterion  •  Justified quotes\nFeedback (Bloom's Taxonomy)  •  Next steps  •  Agent trace log",
    color="#2a1f0a", border_color="#f59e0b", fontsize=11, subfontsize=9)

box(ax, 10.8, 12.6, 3.9, 1.4, "FastAPI Backend",
    "/grade  /health\n/trace  /human-review",
    color="#1a1a0a", border_color="#f59e0b", fontsize=10, subfontsize=8.5)

box(ax, 15.2, 12.6, 4.0, 1.4, "Streamlit UI",
    "Agent trace visualization\nInteractive demo",
    color="#1a1a0a", border_color="#f59e0b", fontsize=10, subfontsize=8.5)

box(ax, 10.8, 11.6, 8.4, 0.75, "LangSmith Observability",
    "Agent tracing & debugging",
    color="#1a1a0a", border_color="#888888", fontsize=9, subfontsize=8)

arrow(ax, 14.7, 16.5, 15.0, 15.7, color="#f59e0b", lw=2.5)   # Agent5 → report
arrow(ax, 15.0, 14.3, 12.75, 14.0, color="#f59e0b", lw=1.5)
arrow(ax, 15.0, 14.3, 17.2, 14.0, color="#f59e0b", lw=1.5)
arrow(ax, 12.75, 13.3, 12.75, 12.6, color="#f59e0b", lw=1.5)   # → FastAPI
arrow(ax, 17.2, 13.3, 17.2, 12.6, color="#f59e0b", lw=1.5)     # → Streamlit
ax.annotate("", xy=(14.5, 11.6), xytext=(14.5, 16.5),
            arrowprops=dict(arrowstyle="-|>", color="#555555", lw=1.2, linestyle="dotted"), zorder=2)

# ═══════════════════════════════════════════════════════════════════════════════
# Row 5 — CONFIG / INFRA
# ═══════════════════════════════════════════════════════════════════════════════
section_rect(ax, 0.4, 9.8, 19.2, 1.5, "#888888")
section_label(ax, 0.5, 11.05, "CONFIGURATION & INFRASTRUCTURE")

config_items = [
    (".env + settings.py\npydantic-settings", "#1e1e1e", "#888888"),
    ("Docker Compose\nQdrant container", "#1e1e1e", "#888888"),
    ("OPENAI_API_KEY\ngpt-4o / gpt-4o-mini", "#1e1e1e", "#888888"),
    ("CRITIC_DISAGREEMENT\nTHRESHOLD = 2.0", "#1e1e1e", "#888888"),
    ("EMBEDDING_MODEL\nBAAI/bge-m3", "#1e1e1e", "#888888"),
    ("LOG_LEVEL\nloguru + tenacity", "#1e1e1e", "#888888"),
]
for i, (lbl, bg, border) in enumerate(config_items):
    bx = 0.6 + i * 3.2
    box(ax, bx, 9.9, 3.0, 1.0, lbl, color=bg, border_color=border, fontsize=8, radius=0.2)

# ═══════════════════════════════════════════════════════════════════════════════
# Legend
# ═══════════════════════════════════════════════════════════════════════════════
legend_items = [
    ("#4a90d9", "Input / State"),
    ("#22c55e", "Agent Pipeline"),
    ("#0ea5e9", "RAG / Vector DB"),
    ("#f59e0b", "Output / API"),
    ("#8b5cf6", "Shared State"),
    ("#ef4444", "Human Escalation"),
]
ax.text(0.6, 9.3, "Legend:", color="white", fontsize=10, fontweight='bold')
for i, (clr, lbl) in enumerate(legend_items):
    bx = 0.6 + i * 3.2
    rect = FancyBboxPatch((bx, 8.7), 0.4, 0.35, boxstyle="round,pad=0.05",
                          facecolor=clr, edgecolor='none', zorder=3)
    ax.add_patch(rect)
    ax.text(bx + 0.55, 8.875, lbl, color='#cccccc', fontsize=9, va='center')

plt.tight_layout(pad=0.5)
plt.savefig("/home/user/Rafid/rafid_architecture.png", dpi=150, bbox_inches='tight',
            facecolor='#0f1117', edgecolor='none')
print("Saved: rafid_architecture.png")
