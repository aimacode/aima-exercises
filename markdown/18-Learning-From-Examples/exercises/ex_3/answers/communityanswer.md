The tree below is one reasonable answer for a driver who has just seen the light turn green. Its attributes, tested from the root, are whether the intersection ahead is clear (a vehicle crossing late on the red, or a pedestrian still on the crossing), whether an emergency vehicle is approaching, whether the car intends to turn left across oncoming traffic, and, in that case, whether oncoming traffic is close; the leaves give the decision.

```
IntersectionClear?
├── No  → Wait
└── Yes → EmergencyVehicleApproaching?
          ├── Yes → Wait (and make room)
          └── No  → TurningLeft?
                    ├── No  → Go
                    └── Yes → OncomingTrafficClose?
                              ├── Yes → Wait (enter the intersection only if allowed)
                              └── No  → Go
```

The order of the tests follows their importance: the clearance of the intersection comes first because it decides the action whatever the other attributes are (a green light gives the right of way, not a clear road), and the oncoming traffic is relevant only when turning left. Hence, it is tested only on that branch. A more complete tree would also test the space beyond the intersection (moving forward when the car would be stuck in the middle of it is wrong even on green), a right turn with pedestrians crossing the side street, and the road conditions. Each such attribute splits one of the leaves above, without changing the structure of the rest of the tree.
