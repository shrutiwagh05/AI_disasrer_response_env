import random

class DisasterEnv:
    def __init__(self, num_locations=3):
        self.num_locations = num_locations
        self.reset()

    def reset(self):
        self.locations = [
            {
                "severity": random.uniform(0.3, 1.0),
                "people": random.randint(20, 150)
            }
            for _ in range(self.num_locations)
        ]
        self.resources = {
            "ambulances": 3,
            "food_kits": 100,
            "rescue_teams": 2
        }
        self.time = 5
        return self.state()

    def state(self):
        return {
            "locations": self.locations,
            "resources": self.resources,
            "time": self.time
        }

    def step(self, action):
        reward = 0

        loc = action.get("target", 0)
        if loc >= self.num_locations:
            return self.state(), 0, True

        location = self.locations[loc]

        if action.get("ambulance") and self.resources["ambulances"] > 0:
            self.resources["ambulances"] -= 1
            saved = min(10, location["people"])
            location["people"] -= saved
            reward += saved / 100

        if action.get("food") and self.resources["food_kits"] > 0:
            self.resources["food_kits"] -= 10
            reward += 0.1

        if action.get("team") and self.resources["rescue_teams"] > 0:
            self.resources["rescue_teams"] -= 1
            reward += location["severity"] * (location["people"] / 100)

        self.time -= 1
        done = self.time <= 0

        return self.state(), min(reward, 1.0), done