import random

def step(state, action):
    if action == 0:
        next_state = state - 1
    elif action == 1:
        next_state = state + 1
    next_state = max(0, min(10, next_state))
    if next_state == 10:
        reward = 1
        done = True
    elif next_state == 0:
        reward = -1
        done = True
    else:
        reward = 0
        done = False
    return next_state, reward, done

"""partie 2"""
def simulation_ep():
    state=5
    done=False
    total_rewards=0
    steps=0
    while not done:
        action = random.choice([0, 1])
        next_state, reward, done = step(state, action)
        state = next_state
        steps +=1
    
    print("Nombre steps :", steps)
    print("recompense finale :", reward)
    print("final position :", state)

simulation_ep()

