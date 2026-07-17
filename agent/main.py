class Agent():
    def __init__(self, world, start):
        self.world = world
        self.current_position = start
        self._actions = {
            "up"    : (-1,  0),
            "down"  : (1 ,  0),
            "right" : (0 ,  1),
            "left"  : (0 , -1),
        }

        self._actions_inverse = {
            (-1,  0) : "up",
            (1 ,  0) : "down",
            (0 ,  1) : "right",
            (0 , -1) : "left"
        }

        self._alpha = 0
        self._beta_col = len(world[0]) - 1
        self._beta_row = len(world) - 1

    def next_path(self, curr_position, action):
        p11, p12 = curr_position
        p21, p22 = self._actions.get(action, (0, 0))

        return (p11 + p21, p12 + p22)
    
    def get_valid_actions(self, curr_position):
        g1, g2 = curr_position

        available_actions = []
        if g1 > self._alpha and g1 <= self._beta_col:
            available_actions.append("up")
        if g1 >= self._alpha and g1 < self._beta_col:
            available_actions.append("down")
        if g2 >= self._alpha and g2 < self._beta_row:
            available_actions.append("right")
        if g2 > self._alpha and g2 <= self._beta_row:
            available_actions.append("left")

        return available_actions
    
    def is_safe(self, world, next_position):
        g1, g2 = next_position
        if world[g1][g2] == 'P' or world[g1][g2] == 'W':
            return False
        return True
    
    def get_safe_actions(self, world, valid_actions, start_position, visited):
        safe_actions = []
        for action in valid_actions:
            next_position = self.next_path(start_position, action)
            # print(next_position)
            if next_position not in visited:
                if self.is_safe(world, next_position):
                    safe_actions.append(action)
        return safe_actions
    
    def simulate_actions(self, final_paths):
        final_actions = []

        for path in final_paths:
            path_actions = []
            for i in range(len(path) - 1):
                a1, b1 = path[i + 1]
                a2, b2 = path[i]

                action_item = a1 - a2, b1 - b2
                path_actions.append(self._actions_inverse.get(action_item))
            final_actions.append(path_actions)
        return final_actions
    
    def simulate(self, world, start, visited, path, buffer_path, final_paths):
        g1, g2 = start
        
        if world[g1][g2] == 'G':
            # print(f"GOLD FOUND GUYS: {path}")
            # final_paths.append(path)
            final_paths.append(list(path))
            return path

        valid_actions = self.get_valid_actions(start)
        safe_actions = self.get_safe_actions(world, valid_actions, start, visited)
        
        for action in safe_actions:
            _next = self.next_path(start, action)
            visited.add(_next)
            path.append(_next)

            buffer_path = self.simulate(world, _next, visited, path, buffer_path, final_paths)

            path.pop()
            visited.discard(_next)

        return final_paths
    
    def simulate_agent(self,):
        visited = set()
        visited.add((0, 0))
        path = [(0, 0)]
        buffer_path = []
        final_paths = []

        final_path_perms = sorted(self.simulate(self.world, (0, 0), visited, path, buffer_path, final_paths))
        final_action_perms = self.simulate_actions(final_path_perms)

        if not len(final_path_perms):
            return False

        return final_path_perms[0], final_action_perms[0]
    

world = [
    ['', '', '', 'W', ''],
    ['', 'P', '', 'P', ''],
    ['P', '', '', '', ''],
    ['', 'G', '', 'P', ''],
    ['', '', '', '', ''],
]

agent = Agent(world=world, start=(0, 0))
print(agent.simulate_agent())