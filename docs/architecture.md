## Ant

The Ant is responsible only for its own state (position and direction).

It has no knowledge of the Grid, rendering, or Langton's Ant rules.
Those responsibilities belong to the Simulation.

This separation keeps the Ant reusable and easy to test.

## Direction

Direction is implemented as a separate type because it is shared by multiple components and encapsulates turning and movement behavior.