Here is a goal tree:

```
goals = [Criminal(West)]
  goals = [American(West), Weapon(y), Sells(West, y, z), Hostile(z)]
  goals = [Weapon(y), Sells(West, y, z), Hostile(z)]    
    goals = [Missile(y), Sells(West, y, z), Hostile(z)]    
    goals = [Sells(West, M1, z), Hostile(z)]    
      goals = [Missile(M1), Owns(Nono, M1), Hostile(Nono)]    
      goals = [Owns(Nono, M1), Hostile(Nono)]    
    goals = [Hostile(Nono)]    
goals = []
```
