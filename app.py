import streamlit as st

st.set_page_config(
    page_title="Defensive Transition Analyst — Storyboard",
    page_icon="🛡️",
    layout="wide",
)

# ── STYLES ────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
[data-testid="stAppViewContainer"] > .main { background: #f0f4f0; }
[data-testid="block-container"] { padding-top: 1.5rem; }

.hero {
    background: linear-gradient(135deg, #052e16 0%, #166534 60%, #16a34a 100%);
    color: white;
    padding: 44px 48px;
    border-radius: 16px;
    margin-bottom: 32px;
    overflow: hidden;
    position: relative;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 280px; height: 280px;
    border-radius: 50%;
    background: rgba(255,255,255,0.04);
}
.hero-badge {
    display: inline-block;
    font-size: 0.9rem; font-weight: 700;
    letter-spacing: 0.13em; text-transform: uppercase;
    background: rgba(255,255,255,0.14); color: #bbf7d0;
    padding: 5px 14px; border-radius: 20px; margin-bottom: 16px;
}
.hero h1 {
    font-size: 2.6rem; font-weight: 800;
    letter-spacing: -0.02em; line-height: 1.15;
    margin-bottom: 10px;
}
.hero p {
    font-size: 1.1rem; color: rgba(255,255,255,0.68);
    line-height: 1.65;
}

.section-label {
    font-size: 0.95rem; font-weight: 800;
    text-transform: uppercase; letter-spacing: 0.13em;
    color: #166534; margin-bottom: 12px;
}

.tool-head {
    background: #166534; color: white;
    padding: 12px 16px; border-radius: 10px 10px 0 0;
    display: flex; align-items: center; gap: 10px;
}
.tool-head h3 {
    font-size: 1rem; font-weight: 700;
    font-family: 'Courier New', monospace; margin: 0;
}
.tool-body {
    background: white; padding: 13px 15px;
    border-radius: 0 0 10px 10px;
    border: 1.5px solid #dcfce7; border-top: none;
    font-size: 1rem; color: #475569; line-height: 1.55;
    margin-bottom: 2px;
}

.legend-strip {
    display: flex; gap: 20px; flex-wrap: wrap;
    background: white; border-radius: 10px;
    padding: 12px 20px; border: 1px solid #e2e8f0;
    font-size: 1rem; color: #64748b;
    margin: 4px 0 2px 0;
}
.legend-item { display: flex; align-items: center; gap: 6px; font-weight: 500; }
.ldot { width: 9px; height: 9px; border-radius: 50%; display: inline-block; flex-shrink: 0; }

.chat-hdr {
    background: linear-gradient(90deg, #14532d, #166534);
    color: white; padding: 15px 22px; border-radius: 12px;
    margin: 24px 0 14px 0;
}
.chat-hdr h2 { font-size: 1.25rem; font-weight: 700; margin: 0; }
.chat-hdr p  { font-size: 0.95rem; color: rgba(255,255,255,0.6); margin: 3px 0 0 0; }

.shared-hdr {
    background: linear-gradient(90deg, #1e3a5f, #1d4ed8);
    color: white; padding: 15px 22px; border-radius: 12px;
    margin: 24px 0 14px 0;
}
.shared-hdr h2 { font-size: 1.25rem; font-weight: 700; margin: 0; }
.shared-hdr p  { font-size: 0.95rem; color: rgba(255,255,255,0.6); margin: 3px 0 0 0; }

.sc-label {
    display: flex; align-items: center; gap: 8px;
    font-size: 0.95rem; font-weight: 800;
    text-transform: uppercase; letter-spacing: 0.12em;
    color: #64748b; margin-bottom: 10px;
}
.sc-num {
    display: inline-flex; align-items: center; justify-content: center;
    width: 28px; height: 28px; border-radius: 50%;
    background: #166534; color: white;
    font-size: 0.85rem; font-weight: 800; flex-shrink: 0;
}
.sc-num.red { background: #b91c1c; }

.frame {
    border-radius: 11px; padding: 14px 13px;
    border: 1.5px solid #cbd5e1; background: #f8fafc;
    height: 100%;
}
.frame.f-user     { border-color: #93c5fd; background: #eff6ff; }
.frame.f-llm      { border-color: #c4b5fd; background: #f5f3ff; }
.frame.f-function { border-color: #bbf7d0; background: #f0fdf4; }
.frame.f-out      { border-color: #fca5a5; background: #fff1f2; }

.f-step  {
    font-size: 0.8rem; font-weight: 800;
    text-transform: uppercase; letter-spacing: 0.12em;
    color: #94a3b8; margin-bottom: 6px;
}
.ab {
    display: inline-block; font-size: 0.88rem; font-weight: 700;
    padding: 3px 10px; border-radius: 10px; margin-bottom: 8px;
    text-transform: uppercase; letter-spacing: 0.04em;
}
.ab-user { background: #dbeafe; color: #1d4ed8; }
.ab-llm  { background: #ede9fe; color: #6d28d9; }
.ab-fn   { background: #dcfce7; color: #166534; }
.ab-out  { background: #fee2e2; color: #b91c1c; }

.f-title {
    font-size: 1rem; font-weight: 700;
    color: #0f172a; margin-bottom: 6px; line-height: 1.3;
}
.f-body  { font-size: 0.95rem; color: #64748b; line-height: 1.5; }
.quote {
    font-style: italic; color: #334155;
    background: rgba(255,255,255,0.75);
    border-left: 3px solid #cbd5e1;
    padding: 7px 10px; border-radius: 0 5px 5px 0;
    margin-top: 7px; font-size: 0.93rem; line-height: 1.5;
}
.frame.f-function .quote { border-left-color: #16a34a; }
.frame.f-out .quote      { border-left-color: #f87171; }
.frame.f-llm .quote      { border-left-color: #a78bfa; }
.frame.f-user .quote     { border-left-color: #60a5fa; }
</style>
""", unsafe_allow_html=True)


# ── HELPERS ───────────────────────────────────────────────────────────────────

def frame(step, actor, ab_cls, title, body, f_cls):
    return f"""
<div class="frame {f_cls}">
  <div class="f-step">{step}</div>
  <span class="ab {ab_cls}">{actor}</span>
  <div class="f-title">{title}</div>
  <div class="f-body">{body}</div>
</div>"""

def render_flow(frames):
    n = len(frames)
    widths = []
    for i in range(n):
        widths.append(4)
        if i < n - 1:
            widths.append(1)
    cols = st.columns(widths)
    fi = 0
    for i, col in enumerate(cols):
        with col:
            if i % 2 == 0:
                st.markdown(frames[fi], unsafe_allow_html=True)
                fi += 1
            else:
                st.markdown(
                    "<div style='text-align:center;color:#cbd5e1;font-size:1.4rem;"
                    "padding-top:36px;'>→</div>",
                    unsafe_allow_html=True,
                )


# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <span class="hero-badge">Premier League 2024/25 · Tracking &amp; Event Data</span>
  <h1>Storyboard of Defensive Transition Analyst</h1>
  <p>How the AI analyst routes user questions across two qualities, Susceptibility to Counter Attack and Reaction to Counter Attack, using function calling.</p>
</div>
""", unsafe_allow_html=True)


# ── TOOLS ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Available Tools</div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="tool-head"><span>📊</span>
      <h3>get_susceptibility_summary()</h3></div>
    <div class="tool-body">Returns a stats driven description of the team's
    structural vulnerability at the exact moment they lose possession in the
    attacking third.</div>
    """, unsafe_allow_html=True)
    with st.expander("✅  Can answer"):
        st.markdown("""
- How exposed is the team at the moment of ball loss?
- How compact or spread out is their shape?
- How many defenders are behind the ball?
- How far are attackers from their own goal?
- How much on-ball or support threat do they give away?
- How do they compare to other Premier League teams?
- What are the team's strengths and weaknesses in susceptibility to counter attacks?
        """)
    with st.expander("❌  Cannot answer"):
        st.markdown("""
- How the team *reacts after* the loss → switch to Reaction quality
- Individual player performance
- Specific matches or opponents
- Other seasons (2024/25 only)
- Attacking or pressing phases
        """)

with c2:
    st.markdown("""
    <div class="tool-head"><span>⚡</span>
      <h3>get_reaction_summary()</h3></div>
    <div class="tool-body">Returns a stats driven description of how quickly
    and effectively the team reorganises during the 6-second danger window
    after a turnover.</div>
    """, unsafe_allow_html=True)
    with st.expander("✅  Can answer"):
        st.markdown("""
- How fast does the team react to a counter attack?
- How many dangerous windows do they concede?
- How compact are they at the start vs end of a danger window?
- How many defenders recover behind the ball?
- Does their shape improve during the danger window?
- How do they compare to other Premier League teams?
- What are the team's strengths and weaknesses in reacting to counter attacks?
        """)
    with st.expander("❌  Cannot answer"):
        st.markdown("""
- Team shape *at the moment of loss* → switch to Susceptibility quality
- Individual player performance
- Specific matches or opponents
- Other seasons (2024/25 only)
- Attacking or possession phases
        """)

with c3:
    st.markdown("""
    <div class="tool-head"><span>🔍</span>
      <h3>search_defensive_transition_knowledge()</h3></div>
    <div class="tool-body">Searches the knowledge base for general concepts
    about defensive transitions, counter attacks, and how to interpret the
    metrics. Shared across both chats.</div>
    """, unsafe_allow_html=True)
    with st.expander("✅  Can answer"):
        st.markdown("""
- What is a dangerous counter attack window?
- What does reaction time mean?
- What is a convex hull / defensive coverage area?
- Why does team spread or compactness matter?
- What is on-ball or support threat?
- How are z-scores used and what do they mean?
        """)
    with st.expander("❌  Cannot answer"):
        st.markdown("""
- Team specific stats → use a summary function instead
- Individual player performance
- Live match decisions or coaching advice
- Topics outside defensive transitions (e.g. set pieces, pressing)
        """)


# ── LEGEND ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="legend-strip">
  <span class="legend-item">
    <span class="ldot" style="background:#3b82f6"></span> User
  </span>
  <span class="legend-item">
    <span class="ldot" style="background:#7c3aed"></span> LLM decision
  </span>
  <span class="legend-item">
    <span class="ldot" style="background:#16a34a"></span> Function executed
  </span>
  <span class="legend-item">
    <span class="ldot" style="background:#ef4444"></span> Out of scope — no function called
  </span>
</div>
""", unsafe_allow_html=True)

st.divider()


# ═════════════════════════════════════════════════════════════════════════════
# CHAT 1 — SUSCEPTIBILITY
# ═════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="chat-hdr">
  <h2>🛡️&nbsp; Chat 1 — Susceptibility to Counter Attack</h2>
  <p>Tools available: get_susceptibility_summary &nbsp;·&nbsp; search_defensive_transition_knowledge</p>
</div>
""", unsafe_allow_html=True)

# Scenario 1
st.markdown(
    '<div class="sc-label"><span class="sc-num">1</span>'
    ' User asks about team susceptibility stats</div>',
    unsafe_allow_html=True,
)
render_flow([
    frame("Frame 1", "👤 User", "ab-user", "Asks a stats question",
          '<div class="quote">"How exposed is Arsenal when they lose the ball '
          'in the attacking third?"</div>', "f-user"),
    frame("Frame 2", "🤖 LLM — Call 1", "ab-llm", "Reads question + tools, decides",
          'Question is about team shape at the moment of ball loss.'
          '<div class="quote">"→ Call <b>get_susceptibility_summary</b>"</div>', "f-llm"),
    frame("Frame 3", "⚙️ Function runs", "ab-fn", "get_susceptibility_summary()",
          'Fetches Arsenal\'s z-scores: compactness, spread, defenders behind ball, '
          'on-ball threat.<div class="quote">"Arsenal\'s defensive coverage area at loss '
          'is poor (z = −1.2). Attackers are far from goal (z = −0.9)…"</div>', "f-function"),
    frame("Frame 4", "🤖 LLM — Call 2", "ab-llm", "Reads result, writes final answer",
          "Receives the stats. Responds in 2 sentences grounded in the data.", "f-llm"),
    frame("Frame 5", "👤 User sees answer", "ab-user", "Answer grounded in data",
          '<div class="quote">"Arsenal are quite exposed when they lose the ball high up '
          'the pitch, with a poor defensive coverage area at the moment of loss. Their '
          'attackers also tend to be far from their own goal, making it difficult to '
          'recover quickly."</div>', "f-user"),
])

st.markdown("<br>", unsafe_allow_html=True)

# Scenario 2
st.markdown(
    '<div class="sc-label"><span class="sc-num red">2</span>'
    ' User asks about the reaction phase — wrong quality selected</div>',
    unsafe_allow_html=True,
)
render_flow([
    frame("Frame 1", "👤 User", "ab-user", "Asks about recovery speed",
          '<div class="quote">"How fast does Arsenal recover after conceding '
          'a counter attack?"</div>', "f-user"),
    frame("Frame 2", "🤖 LLM — Call 1", "ab-llm", "Reads question + tools, decides",
          'The reaction phase is not covered by this chat\'s tools.'
          '<div class="quote">"Neither tool covers this → respond directly."</div>', "f-llm"),
    frame("Frame 3", "⛔ No function called", "ab-out", "Model redirects user",
          '<div class="quote">"That\'s about the reaction phase. Please switch to the '
          'Reaction to Counter Attack quality on the sidebar."</div>', "f-out"),
])

st.divider()


# ═════════════════════════════════════════════════════════════════════════════
# SHARED SCENARIO
# ═════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="shared-hdr">
  <h2>🔍&nbsp; Shared — Applies to Both Chats</h2>
  <p>search_defensive_transition_knowledge is available in both Chat 1 and Chat 2</p>
</div>
""", unsafe_allow_html=True)

# Scenario 3
st.markdown(
    '<div class="sc-label">'
    '<span class="sc-num" style="background:#1d4ed8">3</span>'
    ' User asks a general concept question</div>',
    unsafe_allow_html=True,
)
render_flow([
    frame("Frame 1", "👤 User", "ab-user", "Asks about a concept",
          '<div class="quote">"What does on-ball threat mean in this context?"</div>',
          "f-user"),
    frame("Frame 2", "🤖 LLM — Call 1", "ab-llm", "Reads question + tools, decides",
          'This is a concept question, not team specific stats.'
          '<div class="quote">"→ Call <b>search_defensive_transition_knowledge</b>'
          ' with query = \'on-ball threat\'"</div>', "f-llm"),
    frame("Frame 3", "⚙️ Function runs", "ab-fn", "search_defensive_transition_knowledge()",
          'Searches knowledge base embeddings, returns top 5 matching Q&amp;A results.'
          '<div class="quote">"On-ball threat measures the danger posed by the opponent '
          'who receives the ball after the turnover…"</div>', "f-function"),
    frame("Frame 4", "🤖 LLM — Call 2", "ab-llm", "Reads result, writes final answer",
          "Composes a clear short explanation from the knowledge base results.",
          "f-llm"),
    frame("Frame 5", "👤 User sees answer", "ab-user", "Concept explained",
          '<div class="quote">"On-ball threat measures how much immediate danger the '
          'opponent creates right after winning possession. A high average means the team '
          'consistently gives the ball away in dangerous positions."</div>', "f-user"),
])

st.divider()


# ═════════════════════════════════════════════════════════════════════════════
# CHAT 2 — REACTION
# ═════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="chat-hdr">
  <h2>⚡&nbsp; Chat 2 — Reaction to Counter Attack</h2>
  <p>Tools available: get_reaction_summary &nbsp;·&nbsp; search_defensive_transition_knowledge</p>
</div>
""", unsafe_allow_html=True)

# Scenario 4
st.markdown(
    '<div class="sc-label"><span class="sc-num">4</span>'
    ' User asks about team reaction stats</div>',
    unsafe_allow_html=True,
)
render_flow([
    frame("Frame 1", "👤 User", "ab-user", "Asks a reaction question",
          '<div class="quote">"How quickly does Manchester City reorganise '
          'after a turnover?"</div>', "f-user"),
    frame("Frame 2", "🤖 LLM — Call 1", "ab-llm", "Reads question + tools, decides",
          'Question is about how the team responds during the danger window.'
          '<div class="quote">"→ Call <b>get_reaction_summary</b>"</div>', "f-llm"),
    frame("Frame 3", "⚙️ Function runs", "ab-fn", "get_reaction_summary()",
          'Fetches Man City\'s z-scores: reaction time, dangerous windows, spread '
          'at start/end of danger window.'
          '<div class="quote">"Man City have an excellent reaction time (z = 1.1). '
          'Coverage area tightens significantly during the danger window…"</div>',
          "f-function"),
    frame("Frame 4", "🤖 LLM — Call 2", "ab-llm", "Reads result, writes final answer",
          "Receives the stats. Responds in 2 sentences grounded in the data.", "f-llm"),
    frame("Frame 5", "👤 User sees answer", "ab-user", "Answer grounded in data",
          '<div class="quote">"Manchester City have an excellent reaction time when a '
          'counter attack begins, recovering their shape faster than most Premier League '
          'teams. Their defensive coverage area also tightens significantly during the '
          '6-second danger window."</div>', "f-user"),
])

st.markdown("<br>", unsafe_allow_html=True)

# Scenario 5
st.markdown(
    '<div class="sc-label"><span class="sc-num red">5</span>'
    ' User asks something completely unrelated</div>',
    unsafe_allow_html=True,
)
render_flow([
    frame("Frame 1", "👤 User", "ab-user", "Asks an unrelated question",
          '<div class="quote">"Who is the top scorer in the Premier League '
          'this season?"</div>', "f-user"),
    frame("Frame 2", "🤖 LLM — Call 1", "ab-llm", "Reads question + tools, decides",
          'Not about defensive transitions or the selected team.'
          '<div class="quote">"Neither tool is relevant → respond directly."</div>',
          "f-llm"),
    frame("Frame 3", "⛔ No function called", "ab-out", "Model declines politely",
          '<div class="quote">"That question is outside my scope. I can only answer '
          'questions about the selected team\'s defensive transition behaviour and '
          'related analytical concepts."</div>', "f-out"),
])
