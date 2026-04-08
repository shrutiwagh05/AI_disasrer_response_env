import gradio as gr
import pandas as pd
from environment import DisasterEnv

def run_simulation(num_locations):
    env = DisasterEnv(num_locations=num_locations)
    state = env.reset()

    logs = []
    rewards = []
    total_reward = 0
    step_count = 0
    done = False

    while not done:
        action = {
            "target": step_count % num_locations,
            "ambulance": True,
            "food": True,
            "team": True
        }

        location = state["locations"][action["target"]]

        logs.append(
            f"""
━━━━━━━━━━━━━━━━━━━━━━
🚨 STEP {step_count}

📍 Location {action['target']}
🔥 Severity: {round(location['severity'],2)}
👥 People: {location['people']}

🚑 AI Action:
✔ Ambulance
✔ Food Supply
✔ Rescue Team
━━━━━━━━━━━━━━━━━━━━━━
"""
        )

        state, reward, done = env.step(action)

        rewards.append(round(reward, 2))
        logs.append(f"💰 Reward: {round(reward,2)}\n")

        total_reward += reward
        step_count += 1

    avg_reward = total_reward / len(rewards)

    summary = f"""
🏁 FINAL PERFORMANCE

🚀 Total Score: {round(total_reward,2)}
📊 Avg Efficiency: {round(avg_reward,2)}

🧠 Insight:
Higher score = better rescue prioritization
"""

    df = pd.DataFrame({
        "Step": list(range(len(rewards))),
        "Reward": rewards
    })

    return "\n".join(logs), df, summary


custom_css = """
body, .gradio-container {
    background: #0b0f1a !important;
    color: #e2e8f0 !important;
}

#header-banner {
    background: linear-gradient(135deg, #1a1f35, #0f1628);
    border-radius: 20px;
    padding: 40px;
    margin-bottom: 20px;
}

.card-panel {
    background: #131929;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 15px;
}

textarea {
    background: #0d1220 !important;
    color: #a8c5da !important;
    border-radius: 10px !important;
}

#run-btn {
    background: linear-gradient(135deg, #ff6433, #ff3d6e) !important;
    border-radius: 10px !important;
    font-weight: bold !important;
}
"""

with gr.Blocks(css=custom_css, title="AI Disaster Response") as demo:

    with gr.Group(elem_id="header-banner"):
        gr.Markdown("""
# 🚨 AI Disaster Response System  
### Real-time simulation of intelligent rescue decisions
""")

    with gr.Group(elem_classes="card-panel"):
        with gr.Row():
            num_locations = gr.Slider(2, 6, value=3, step=1, label="🌍 Locations")
            run_btn = gr.Button("🚀 Run Simulation", elem_id="run-btn")

    with gr.Group(elem_classes="card-panel"):
        log_output = gr.Textbox(label="📋 Simulation Log", lines=18)

    with gr.Row():
        with gr.Column(scale=2):
            graph_output = gr.LinePlot(
                x="Step",
                y="Reward",
                title="📈 Reward Optimization"
            )
        with gr.Column(scale=1):
            summary_output = gr.Textbox(label="🏁 Summary", lines=8)

    run_btn.click(
        fn=run_simulation,
        inputs=[num_locations],
        outputs=[log_output, graph_output, summary_output]
    )

demo.launch(inbrowser=True)