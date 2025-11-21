import random
import sys
from typing import List
import random


DEFAULT_STATE = '       | ###  -| # #  +| # ####|       '


class Action:

    def __init__(self, name, dx, dy):
        self.name = name
        self.dx = dx
        self.dy = dy


ACTIONS = [
    Action('UP', 0, -1),
    Action('RIGHT', +1, 0),
    Action('DOWN', 0, +1),
    Action('LEFT', -1, 0)
]


class State:

    def __init__(self, env, x, y):
        self.env = env
        self.x = x
        self.y = y

    def clone(self):
        return State(self.env, self.x, self.y)

    def is_legal(self, action):
        cell = self.env.get(self.x + action.dx, self.y + action.dy)
        return cell is not None and cell in ' +-'
    
    def legal_actions(self, actions):
        legal = []
        for action in actions:
            if self.is_legal(action):
                legal.append(action)
        return legal
    
    def reward(self):
        cell = self.env.get(self.x, self.y)
        if cell is None:
            return None
        elif cell == '+':
            return +10
        elif cell == '-':
            return -10
        else:
            return 0

    def at_end(self):
        return self.reward() != 0

    def execute(self, action):
        self.x += action.dx
        self.y += action.dy
        return self

    def __str__(self):
        tmp = self.env.get(self.x, self.y)
        self.env.put(self.x, self.y, 'A')
        s = ' ' + ('-' * self.env.x_size) + '\n'
        for y in range(self.env.y_size):
            s += '|' + ''.join(self.env.row(y)) + '|\n'
        s += ' ' + ('-' * self.env.x_size)
        self.env.put(self.x, self.y, tmp)
        return s


class Env:

    def __init__(self, string):
        self.grid = [list(line) for line in string.split('|')]
        self.x_size = len(self.grid[0])
        self.y_size = len(self.grid)

    def get(self, x, y):
        if x >= 0 and x < self.x_size and y >= 0 and y < self.y_size:
            return self.grid[y][x]
        else:
            return None

    def put(self, x, y, val):
        if x >= 0 and x < self.x_size and y >= 0 and y < self.y_size:
            self.grid[y][x] = val

    def row(self, y):
        return self.grid[y]

    def random_state(self):
        x = random.randrange(0, self.x_size)
        y = random.randrange(0, self.y_size)
        while self.get(x, y) != ' ':
            x = random.randrange(0, self.x_size)
            y = random.randrange(0, self.y_size)
        return State(self, x, y)


class QTable:

    def __init__(self, env: Env, actions: List[Action]):
        # initialize your q table
        self.x_size = env.x_size
        self.y_size = env.y_size
        self.actions = actions
        self.environment = env

        self.q_table = [[[0 for _ in range(len(actions))]
                         for _ in range(self.y_size)]
                         for _ in range(self.x_size)]

    def get_q(self, state: State, action: Action) -> float:
        # return the value of the q table for the given state, action
        action_idx = self.actions.index(action)
        return self.q_table[state.x][state.y][action_idx]

    def get_q_row(self, state: State) -> List[float]:
        # return the row of q table corresponding to the given state
        return self.q_table[state.x][state.y]

    def set_q(self, state: State, action: Action, val: float) -> None:
        # set the value of the q table for the given state, action
        action_idx = self.actions.index(action)
        self.q_table[state.x][state.y][action_idx] = val

    def learn_episode(self, alpha: float = .10, gamma: float = .90) -> None:
        # with the given alpha and gamma values,
        # from a random initial state,
        # consider a random legal action, execute that action,
        # compute the reward, and update the q table for (state, action).
        # repeat until an end state is reached (thus completing the episode)
        # also print the state after each action
        state: State = self.environment.random_state()
        print(state)

        while not state.at_end():
            old_state = state.clone()
            legal_actions = state.legal_actions(self.actions)
            action = random.choice(legal_actions)
            state.execute(action)
            print(state)

            max_q = max(self.get_q_row(state))
            sample = state.reward() + (gamma * max_q)
            old_q = self.get_q(old_state, action)
            new_q = ((1 - alpha) * old_q) + (alpha * sample)
            self.set_q(old_state, action, new_q)
    
    def learn(self, episodes: int = 100, alpha: float = .10, gamma: float = .90) -> None:
        # run <episodes> number of episodes for learning with the given alpha and gamma
        for _ in range(episodes):
            self.learn_episode(alpha, gamma)

    def __str__(self):
        # return a string for the q table as described in the assignment
        result = ""
        for i in range(len(self.actions)):
            result += "\n" + self.actions[i].name + "\n"
            for y in range(self.y_size):
                row_parts = []
                for x in range(self.x_size):
                    q_val = self.q_table[x][y][i]
                    if q_val == 0:
                        row_parts.append('----')
                    else:
                        row_parts.append(f"{q_val:.2f}")
                result += '\t'.join(row_parts) + "\n"
        return result


if __name__ == "__main__":
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        env = Env(sys.argv[2] if len(sys.argv) > 2 else DEFAULT_STATE)
        if cmd == 'learn':
            qt = QTable(env, ACTIONS)
            qt.learn(100)
            print(qt)