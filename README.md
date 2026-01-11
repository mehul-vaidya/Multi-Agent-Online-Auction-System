#### Built a multi-agent online auction system with autonomous bidder agents using game-theoretic strategies, simulating competitive and cooperative behaviors in a distributed AI environment.
#### Enhancement for Coalition / cooperative agents is done in seperate project

###### strategies.py contain three strategy
- 1.bid at fair price
- 2.bid at slightly lower price
- 3.bid at slightly higher price

###### agents.py 
- contains bidding agent which bid and output price as per stategy passed to him

###### auctioneer.py 
- contains auctioneer who takes bids from bidder and perform auction process

###### simulation.py 
- create four bidder with  price , budget and strategy and call auctioner


###### how to run
- python simulation.py



