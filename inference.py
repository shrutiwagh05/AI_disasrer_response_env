from environment import DisasterEnv

env = DisasterEnv(num_locations=3)

print("[START]")

state = env.reset()

done = False
step_count = 0
total_reward = 0.0

while not done:
    action = {
        "target": step_count % 3,
        "ambulance": True,
        "food": True,
        "team": True
    }

    state, reward, done = env.step(action)
    reward = max(0.0, min(1.0, reward))

    # ensure clean formatting
    reward = round(float(reward), 3)

    print(f"[STEP] step={step_count} reward={reward}")

    total_reward += reward
    step_count += 1

# final formatting
total_reward = round(total_reward, 3)

print(f"[END] total_reward={total_reward}")