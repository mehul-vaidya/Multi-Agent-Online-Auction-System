from agents import BidderAgent
from strategies import truthful_strategy, aggressive_strategy, conservative_strategy
from auctioneer import Auctioneer
import random

# def run_simulation():
#     bidders = [
#         BidderAgent(agent_id=1, valuation=100, budget=120, strategy=truthful_strategy),
#         BidderAgent(agent_id=2, valuation=90, budget=110, strategy=aggressive_strategy),
#         BidderAgent(agent_id=3, valuation=80, budget=100, strategy=conservative_strategy),
#         BidderAgent(agent_id=4, valuation=70, budget=90, strategy=truthful_strategy),
#     ]
#
#     auctioneer = Auctioneer(bidders)
#     winner, final_price = auctioneer.conduct_english_auction()
#
#     if winner:
#         print(f"\n🏆 Winner: Agent {winner.agent_id}")
#         print(f"Final Price: {final_price:.2f}")
#         print(f"Winner Valuation: {winner.valuation}")
#         print(f"Utility: {winner.valuation - final_price:.2f}")
#     else:
#         print("No winner")
#
# if __name__ == "__main__":
#     run_simulation()


import random

def run_simulation():
    bidders = []

    strategies = [
        truthful_strategy,
        aggressive_strategy,
        conservative_strategy
    ]

    for i in range(4):
        valuation = random.randint(60, 120)
        budget = valuation + random.randint(10, 30)
        strategy = random.choice(strategies)

        bidders.append(
            BidderAgent(
                agent_id=i+1,
                valuation=valuation,
                budget=budget,
                strategy=strategy
            )
        )

    auctioneer = Auctioneer(bidders)
    winner, final_price = auctioneer.conduct_english_auction()

    if winner:
        print(f"\n🏆 Winner: Agent {winner.agent_id}")
        print(f"Final Price: {final_price:.2f}")
        print(f"Winner Valuation: {winner.valuation}")
        print(f"Utility: {winner.valuation - final_price:.2f}")
    else:
         print("No winner")

if __name__ == "__main__":
     run_simulation()

