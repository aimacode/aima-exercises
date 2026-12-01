The exercise asks for a personal inventory, and any two answers will differ; what follows is a fragment of the extension of the upper ontology obtained from an ordinary morning, with the categories attached to the nodes of Figure 12.1 and a listing of objects with their categories and some of the relations satisfied by the members of each category. Every object is in a category and every category is attached to the hierarchy.

Hierarchy (each line is a subcategory of the one above it with less indentation; as in the figure, the categories need not be disjoint):

```
Anything
  AbstractObjects
    Sets
      Categories (Food, Carpets)
    Numbers
    RepresentationalObjects
      Measurements
        Times (7:00, 30 minutes)   Weights (one pound)   MonetaryValues ($7)
      Sentences
      Documents
        Newspapers (the daily newspaper)   News items
      Music (a song on the radio)
  GeneralizedEvents
    Intervals
      Days (today)   Mornings
    Places
      Buildings (Soda Hall, my home)   Rooms (kitchen, office)   Cities
    PhysicalObjects
      Things
        Animals
          Humans (Professor Fateman, me)   Chickens
        Agents
          Humans   Organizations (the university)
        BodyParts (tongue, hand)
        Artifacts
          Furniture (bed, table)   Carpets   Vehicles (my car)   Devices (alarm clock, phone)
          Containers (cup, bottle)
        NaturalObjects (the sun, trees)
      Stuff
        Liquid (milk, coffee, water)   Gas (gasoline vapour, air)   Solid
        Food (chicken curry, bread, milk)
    Processes
      Actions
        WakingUp   Walking   Driving   Talking   Eating   Reading
      NaturalProcesses (sunrise, rain)
```

Listing (object: categories; relations):

- me: Humans, Agents; $\mathit{Owns}(\mathit{Me}, \mathit{MyCar})$, $\mathit{Height}(\mathit{Me})$ is a length, $\mathit{PartOf}(\mathit{MyTongue}, \mathit{Me})$.
- WakingUp today: WakingUp (a subcategory of Actions); $\mathit{During}(\cdot, \mathit{Morning})$, agent $\mathit{Me}$; every member $e$ of WakingUp satisfies $\mathit{Asleep}(\mathit{Agent}(e))$ before $e$ and $\lnot\mathit{Asleep}$ after it.
- the milk in my cup: Milk (Liquid, Food); $\mathit{In}(\cdot, \mathit{MyCup})$, $\mathit{Volume} = \mathit{Liters}(0.2)$; every member of Milk is a Liquid at room temperature and is $\mathit{Drinkable}$.
- the daily newspaper: Newspapers; $\mathit{Publisher}$, $\mathit{Date} = \mathit{Today}$, $\mathit{Contains}(\cdot, \mathit{NewsItem}_i)$; each member of Newspapers is a physical copy of a Document.
- driving to campus: Driving; $\mathit{Agent} = \mathit{Me}$, $\mathit{Vehicle} = \mathit{MyCar}$, $\mathit{From} = \mathit{Home}$, $\mathit{To} = \mathit{SodaHall}$, $\mathit{Consumes}(\cdot, \mathit{Gasoline})$.
- Soda Hall: Buildings; $\mathit{PartOf}(\cdot, \mathit{Campus})$, $\mathit{Contains}(\cdot, \mathit{Office})$.
- the carpet: Carpets (Artifacts); $\mathit{In}(\cdot, \mathit{Office})$, $\mathit{MadeOf}(\cdot, \mathit{Wool})$.
- talking with Professor Fateman: Talking; $\mathit{Participants} = \lbrace \mathit{Me}, \mathit{Fateman}\rbrace$, $\mathit{Topic}$.
- chicken curry at lunch: Food (Stuff), and the eating of it is an Eating event; $\mathit{Contains}(\cdot, \mathit{Chicken})$, $\mathit{Price} = \$7$.
- \$7: MonetaryValues; $\mathit{Dollars}(7)$, $\mathit{Dollars}(7) < \mathit{Dollars}(10)$.
- the sun: NaturalObjects; $\mathit{Rises}$ every morning (a NaturalProcess).
- the song on the radio: Music (RepresentationalObjects); a performance of it is a Process, and the broadcast is an event during the drive.
