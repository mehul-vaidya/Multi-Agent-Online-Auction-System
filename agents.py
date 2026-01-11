import random

class Agent:
    def __init__(self, agent_id):
        self.agent_id = agent_id


class BidderAgent(Agent):
    def __init__(self, agent_id, valuation, budget, strategy):
        super().__init__(agent_id)
        self.valuation = valuation
        self.budget = budget
        self.strategy = strategy

    def bid(self, current_price):
        bid_amount = self.strategy(self, current_price)

        if bid_amount > self.budget:
            return 0

        return max(0, bid_amount)
