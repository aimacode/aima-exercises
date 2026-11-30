**PEAS descriptions.**

| Activity | Performance measure | Environment | Actuators | Sensors |
|---|---|---|---|---|
| Gymnastics floor routine | judges' score (difficulty and execution), no falls or steps out of bounds, within the time limit | floor mat, its boundary, music, judges | legs, arms, whole body | eyes, vestibular system, proprioception, ears (music) |
| Exploring Titan's subsurface oceans | area mapped, scientific data collected and transmitted, survival of the probe, energy used | ice crust, liquid ocean, currents, seafloor | thrusters and rudders, drill, sampling arm, lights, radio transmitter | sonar, cameras, chemical and temperature sensors, pressure gauge, inertial unit |
| Playing soccer | goals scored minus goals conceded, winning, fair play | field, ball, teammates, opponents, referee | legs and body (run, kick, head, pass) | eyes, ears, touch, proprioception |
| Shopping for used AI books online | books obtained that were wanted, total price, condition, delivery time | web sites, sellers, other buyers, payment and delivery services | follow links, fill in forms, place orders, pay | the contents of web pages (text, images) |
| Practicing tennis against a wall | improvement of the strokes, length of the rallies | court, wall, ball | arms and legs, racket | eyes, ears, proprioception |
| Performing a high jump | height cleared without knocking the bar | runway, bar, uprights, landing mat | legs, arms, body | eyes, proprioception, touch |
| Bidding at an auction | item won, price paid compared to its value to me | auctioneer, other bidders, item | place a bid (amount), raise a hand or click | eyes and ears (or the screen): current price, bids, time left |

**Environment properties.** Some entries are judgment calls; the note after the table explains the less obvious ones.

| Activity | Observable | Agents | Deterministic | Episodic | Static | Discrete |
|---|---|---|---|---|---|---|
| Floor routine | fully | single | stochastic | sequential | static | continuous |
| Titan oceans | partially | single | stochastic | sequential | dynamic | continuous |
| Soccer | partially | multi | stochastic | sequential | dynamic | continuous |
| Shopping for books | partially | single (or multi) | stochastic | sequential | static | discrete |
| Tennis against a wall | fully | single | stochastic | episodic | dynamic | continuous |
| High jump | fully | single | stochastic | sequential | static | continuous |
| Auction | partially | multi | stochastic | sequential | dynamic | discrete |

Notes: all are known environments except Titan's oceans, whose physics and geography are largely unknown. In the floor routine the environment itself does not change, so I call it static, but the gymnast's body is in motion and the routine must keep time with the music; it is stochastic because the outcome of each element (landing) is not certain. The judges are not agents in the sense of acting on the environment. For shopping, other buyers and sellers can be treated as part of the environment (single agent) or, if they compete for the same book, as agents; prices and availability can change while one browses, so "static" is an approximation (semidynamic would also do). For tennis against a wall, each rally is nearly independent of the previous ones, so it can be considered episodic; within a rally it is sequential. An auction is discrete in the bids, and dynamic because other bidders act while one decides.
