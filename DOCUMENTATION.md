## Code Documentation

Below is a general overview of the code I added to `qlearn.py`.

#### `__init__`
My `QTable` class takes in the environment and list of actions and parameters and tracks the following variables:
- `x_size` and `y_size`, which are the dimensions of the environment grid,
- `actions`, which is the set of possible actions the agent can perform (the four cardinal directionsw).
- `environment`, which is the `Env` object that represents the environment the agent is acting in.
- `q_table`, which is a 3D matrix that is x by y by 4, i.e., Q-values for all four actions for each (x, y) coordinate; all values are initialized to 0.

#### `get_q`
This function takes a state (which are the x and y coordinates) and action as parameters and returns the q-value for that (x, y, action) combination in the q-table.

#### `get_q_row`
This function just takes a state as a parameter and returns the q-values for all four actions at that (x, y) position.

#### `set_q`
This function takes a state, action, and value as paramters. It sets the q-value for that (x, y, action) combination to the provided value.

#### `learn_episode`
This is the main function of the class that handles a single update for the q-table. It takes in alpha and gamma values as parameters. It picks a random initial state. And then, while the agent is not at the end state, it executes a loop where it does the following: (1) find all legal actions from the current state, (2) pick one of those actions, (3) execute the action, (4) compute the equation from the slides for updating a q-value based on a single sample (utilizing the alpha and gamma parameters), and (5) sets the q-value for the old state (the state you were in when you executed the action) in the q-table to that computed value.

#### `learn`
This function takes in alpha, gamma, and a number of episodes to learn. Then it just calls `learn_episode` for the number of episodes provided, updating the q-table each time.

#### `__str__`
This function prints the whole q-table in a manner similar as displayed in the assignment PDF.

## Testing

I tested my code on Tux and payed attention to the final values of my q-table.