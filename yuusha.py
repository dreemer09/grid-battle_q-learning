import pygame
import random
import pickle
import os     

ALPHA = 0.1      # Learning Rate
GAMMA = 0.9      # Discount Factor
EPSILON = 0.1      # Exploration Rate

QPATHLOAD = 'log/x.pkl'
QPATHSAVE = 'log/x.pkl'

class Hero(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.normal_sheet = pygame.image.load("assets/Hero Knight/Sprites/Attack1.png").convert_alpha()
        self.normal_frames = [self.framer(i, 180, 180, self.normal_sheet) for i in range(7)]
        
        self.heavy_sheet = pygame.image.load("assets/Hero Knight/Sprites/Attack2.png").convert_alpha()
        self.heavy_frames = [self.framer(i, 180, 180, self.heavy_sheet) for i in range(7)]
            
        self.death_sheet = pygame.image.load("assets/Hero Knight/Sprites/Death.png").convert_alpha()
        self.death_frames = [self.framer(i, 180, 180, self.death_sheet) for i in range(11)]
        
        self.hit_sheet = pygame.image.load("assets/Hero Knight/Sprites/Take Hit.png").convert_alpha()
        self.hit_frames = [self.framer(i, 180, 180, self.hit_sheet) for i in range(4)]
        
        self.idle_sheet = pygame.image.load("assets/Hero Knight/Sprites/Idle.png").convert_alpha()
        self.idle_frames = [self.framer(i, 180, 180, self.idle_sheet) for i in range(11)]

        self.run_sheet = pygame.image.load("assets/Hero Knight/Sprites/Run.png").convert_alpha()
        self.run_frames = [self.framer(i, 180, 180, self.run_sheet) for i in range(8)]

        self.state = "idle"
        self.hp = 5
        self.max_hp = 5
        self.empowered = False 
        
        self.grid_pos = [0, 1] 
        self.animation_speed = 0.15
        self.frame_index = 0
        self.animation_finished = False 
        self.move_speed = 5 
        self.image = self.idle_frames[0]
        
        self.grid_origin = (50, 50)
        self.tile_size = (100, 100)
        
        start_x = self.grid_origin[0] + (self.grid_pos[0] * self.tile_size[0])
        start_y = self.grid_origin[1] + (self.grid_pos[1] * self.tile_size[1])
        self.rect = self.image.get_rect(topleft=(start_x, start_y))

        self.target_pixel_pos = pygame.math.Vector2(start_x, start_y)
        self.current_pixel_pos = pygame.math.Vector2(start_x, start_y)

    def framer(self, frame_num, width, height, spritesheet):
        image = pygame.Surface((width, height)).convert_alpha()
        image.blit(spritesheet, (0, 0), (frame_num * width, 0, width, height))
        image.set_colorkey((0, 0, 0)) 
        return image

    def action(self, new_state):
        if self.state == "death": return
        if self.state == "idle" or new_state == "hit" or new_state == "death":
            self.state = new_state
            self.frame_index = 0
            self.animation_finished = False

    def mover(self, dx, dy):
        if self.state != "idle": return

        new_col = self.grid_pos[0] + dx
        new_row = self.grid_pos[1] + dy

        if 0 <= new_col <= 1 and 0 <= new_row <= 2:
            self.grid_pos[0] = new_col
            self.grid_pos[1] = new_row
            self.empowered = False 
            
            target_x = self.grid_origin[0] + (new_col * self.tile_size[0])
            target_y = self.grid_origin[1] + (new_row * self.tile_size[1])
            self.target_pixel_pos = pygame.math.Vector2(target_x, target_y)
            self.action("run")

    def update(self):
        if    self.state == 'normal':  frames = self.normal_frames
        elif  self.state == 'heavy':   frames = self.heavy_frames
        elif  self.state == 'death':   frames = self.death_frames
        elif  self.state == 'hit':     frames = self.hit_frames
        elif  self.state == 'run':     frames = self.run_frames
        else:                          frames = self.idle_frames

        if self.state == 'run':
            direction = self.target_pixel_pos - self.current_pixel_pos
            if direction.length() < self.move_speed:
                self.current_pixel_pos = self.target_pixel_pos
                self.state = "idle"
            else:
                direction = direction.normalize() * self.move_speed
                self.current_pixel_pos += direction

        self.frame_index += self.animation_speed
        
        if self.frame_index >= len(frames):
            if self.state == 'death':
                self.frame_index = len(frames) - 1
                self.animation_finished = True 
            else:
                self.frame_index = 0
                self.state = "idle"
                self.animation_finished = True

        self.image = frames[int(self.frame_index)]
        self.rect.topleft = (int(self.current_pixel_pos.x), int(self.current_pixel_pos.y))

class Villain(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        
        self.normal_sheet = pygame.image.load("assets/Evil Wizard Dark/Sprites/Attack1.png").convert_alpha()
        self.normal_frames = [pygame.transform.flip(self.framer(i, 250, 250, self.normal_sheet), True, False) for i in range(8)]
        
        self.heavy_sheet = pygame.image.load("assets/Evil Wizard Dark/Sprites/Attack2.png").convert_alpha()
        self.heavy_frames = [pygame.transform.flip(self.framer(i, 250, 250, self.heavy_sheet), True, False) for i in range(8)]
        
        self.death_sheet = pygame.image.load("assets/Evil Wizard Dark/Sprites/Death.png").convert_alpha()
        self.death_frames = [pygame.transform.flip(self.framer(i, 250, 250, self.death_sheet), True, False) for i in range(7)]
        
        self.hit_sheet = pygame.image.load("assets/Evil Wizard Dark/Sprites/Take hit.png").convert_alpha()
        self.hit_frames = [pygame.transform.flip(self.framer(i, 250, 250, self.hit_sheet), True, False) for i in range(3)]
        
        self.idle_sheet = pygame.image.load("assets/Evil Wizard Dark/Sprites/Idle.png").convert_alpha()
        self.idle_frames = [pygame.transform.flip(self.framer(i, 250, 250, self.idle_sheet), True, False) for i in range(8)]
        
        self.run_sheet = pygame.image.load("assets/Evil Wizard Dark/Sprites/Run.png").convert_alpha()
        self.run_frames = [pygame.transform.flip(self.framer(i, 250, 250, self.run_sheet), True, False) for i in range(8)]
        
        self.charge_sheet = pygame.image.load("assets/Evil Wizard Dark/Sprites/Jump.png").convert_alpha()
        self.charge_frames = [pygame.transform.flip(self.framer(i, 250, 250, self.run_sheet), True, False) for i in range(2)]
 
        self.state = "idle"
        self.hp = 20
        self.max_hp = 20
        self.grid_pos = [2, 1] 
        self.animation_speed = 0.15
        self.frame_index = 0
        self.animation_finished = False 
        self.move_speed = 5 
        self.image = self.idle_frames[0]
        
        self.grid_origin = (50, 50)
        self.tile_size = (100, 100)
        
        self.is_charged = False
        self.charge_turns = 0 
        self.danger_tiles = [] 
        
        self.intention = 0
        self.next_move_dir = 0
        
        self.render_offset = pygame.math.Vector2(-25, -50)
        
        start_x = self.grid_origin[0] + (self.grid_pos[0] * self.tile_size[0]) + self.render_offset.x
        start_y = self.grid_origin[1] + (self.grid_pos[1] * self.tile_size[1]) + self.render_offset.y
        
        self.rect = self.image.get_rect(topleft=(start_x, start_y))
        self.target_pixel_pos = pygame.math.Vector2(start_x, start_y)
        self.current_pixel_pos = pygame.math.Vector2(start_x, start_y)

    def framer(self, frame_num, width, height, spritesheet):
        image = pygame.Surface((width, height)).convert_alpha()
        image.blit(spritesheet, (0, 0), (frame_num * width, 0, width, height))
        image.set_colorkey((0, 0, 0)) 
        return image

    def action(self, new_state):
        if self.state == "death": return
        if self.state == "idle" or new_state == "hit" or new_state == "death":
            self.state = new_state
            self.frame_index = 0
            self.animation_finished = False

    def mover(self, dy):
        if self.state != "idle": return
        new_col = 2 
        new_row = self.grid_pos[1] + dy

        if 0 <= new_row <= 2:
            self.grid_pos[0] = new_col
            self.grid_pos[1] = new_row
            
            target_x = self.grid_origin[0] + (new_col * self.tile_size[0]) + self.render_offset.x
            target_y = self.grid_origin[1] + (new_row * self.tile_size[1]) + self.render_offset.y
            
            self.target_pixel_pos = pygame.math.Vector2(target_x, target_y)
            self.action("run")

    def future(self):
        self.next_move_dir = 0 
        
        if self.charge_turns == 1:
            self.intention = 3 
            return
        elif self.charge_turns == 2:
            self.intention = 4 
            return

        roll = random.random()
        if roll < 0.3:
            self.intention = 1 
            valid_moves = []
            if self.grid_pos[1] > 0: 
                valid_moves.append(-1)
            if self.grid_pos[1] < 2: 
                valid_moves.append(1)
                
            self.next_move_dir = random.choice(valid_moves)
            
        elif roll < 0.6:
            self.intention = 2 
        else:
            self.intention = 3 

    def execute(self, hero_ref):
        damage = 0
        hit_occurred = False

        if self.intention == 1: 
            self.mover(self.next_move_dir)
            self.danger_tiles = [] 

        elif self.intention == 2: 
            v_row = self.grid_pos[1]
            self.danger_tiles = [[0, v_row], [1, v_row]]
            self.action("normal")
            if hero_ref.grid_pos in self.danger_tiles:
                damage = 1
                hit_occurred = True

        elif self.intention == 3: 
            if self.charge_turns == 0:
                self.charge_turns = 1
                self.action("charge")
                self.danger_tiles = []
            elif self.charge_turns == 1:
                self.action("charge") 
                if self.grid_pos == [2,1]:
                    self.danger_tiles = [[0,0], [0,1], [1,1], [0,2]]
                elif self.grid_pos == [2,0]:
                    self.danger_tiles = [[0,0], [0,1], [1,0]]
                elif self.grid_pos == [2,2]:
                    self.danger_tiles = [[0,1], [0,2], [1,2]]
                self.charge_turns = 2
                self.is_charged = True

        elif self.intention == 4: 
            self.action("heavy")
            if hero_ref.grid_pos in self.danger_tiles:
                damage = 3
                hit_occurred = True
            
            self.is_charged = False
            self.charge_turns = 0
            self.danger_tiles = []

        return damage, hit_occurred

    def update(self):
        if    self.state == 'normal':  frames = self.normal_frames
        elif  self.state == 'heavy':   frames = self.heavy_frames
        elif  self.state == 'death':   frames = self.death_frames
        elif  self.state == 'hit':     frames = self.hit_frames
        elif  self.state == 'run':     frames = self.run_frames
        elif  self.state == 'charge':  frames = self.charge_frames
        else:                          frames = self.idle_frames

        if self.state == 'run':
            direction = self.target_pixel_pos - self.current_pixel_pos
            if direction.length() < self.move_speed:
                self.current_pixel_pos = self.target_pixel_pos
                self.state = "idle"
            else:
                direction = direction.normalize() * self.move_speed
                self.current_pixel_pos += direction

        self.frame_index += self.animation_speed
        
        if self.frame_index >= len(frames):
            if self.state == 'death':
                self.frame_index = len(frames) - 1
                self.animation_finished = True 
            else:
                self.frame_index = 0
                self.state = "idle"
                self.animation_finished = True

        self.image = frames[int(self.frame_index)]
        self.rect.topleft = (int(self.current_pixel_pos.x), int(self.current_pixel_pos.y))

class Q_Matrix:
    def __init__(self):
        self.qtable = {}
        self.reward = 0
        self.regression = 0
        self.turn = 0
        self
        self.load()

    def load(self):
        if os.path.exists(QPATHLOAD):
            try:
                with open(QPATHLOAD, "rb") as f:
                    data = pickle.load(f)
                    self.qtable = data.get("qtable", {})
                    # self.regression = data.get("regression", 0)
                    # self.turn = data.get("turn", 0)
            except Exception as e:
                print(f"Error: {e}")

    def save(self):
        try:
            with open(QPATHSAVE, "wb") as f:
                data = {
                    "qtable": self.qtable,
                    "regression": self.regression,
                    "turn": self.turn
                }
                pickle.dump(data, f)
        except Exception as e:
            print(f"Error: {e}")

    def status(self, hero, villain):
        is_standing_on_danger = 1 if list(hero.grid_pos) in villain.danger_tiles else 0
        intent = villain.intention
        return (
            hero.grid_pos[0], 
            hero.grid_pos[1], 
            villain.grid_pos[1], 
            int(hero.empowered), 
            int(villain.is_charged),
            is_standing_on_danger,
            intent
        )

    def action(self, state):
        if state not in self.qtable:
            self.qtable[state] = [0.0] * 7 
        
        hero_x = state[0]
        hero_y = state[1]
        empowered = state[3]
        
        valid_actions = [0] 
        
        if hero_y > 0: valid_actions.append(1)
        if hero_y < 2: valid_actions.append(2)
        if hero_x > 0: valid_actions.append(3)
        if hero_x < 1: valid_actions.append(4)
        valid_actions.append(6) if empowered else valid_actions.append(5)        
        
        if random.random() < EPSILON:
            return random.choice(valid_actions)
        else:
            all_q_values = self.qtable[state]
            valid_q_values = [all_q_values[i] for i in valid_actions]
            max_val = max(valid_q_values)
            candidates = [i for i in valid_actions if all_q_values[i] == max_val]
            return random.choice(candidates)

    def learn(self, state, action_index, reward, next_state):
        if state not in self.qtable:
            self.qtable[state] = [0.0] * 7
        if next_state not in self.qtable:
            self.qtable[next_state] = [0.0] * 7

        old_value = self.qtable[state][action_index]
        next_max = max(self.qtable[next_state])
        
        new_value = (1 - ALPHA) * old_value + ALPHA * (reward + GAMMA * next_max)
        self.qtable[state][action_index] = new_value

class GameMaster:
    def __init__(self, hero, villain, agent):
        self.hero = hero
        self.villain = villain
        self.agent = agent
        
        self.turn_delay = 1.25
        self.last_step_time = pygame.time.get_ticks()
        
        self.score = 0
        self.last_action = 0
        self.game_over_wait = False
        self.victory = False
        
        initial_state = self.agent.status(self.hero, self.villain)
        self.ui_cached_state = initial_state
        if initial_state in self.agent.qtable:
            self.ui_cached_qvalues = self.agent.qtable[initial_state]
        else:
            self.ui_cached_qvalues = [0.0] * 7
        
        
    def resolve(self, hero_action):
        reward = -0.5
        was_in_danger = list(self.hero.grid_pos) in self.villain.danger_tiles

        if hero_action == 0: 
            self.hero.empowered = True
            reward += 0.4
        elif hero_action == 1: self.hero.mover(0, -1)
        elif hero_action == 2: self.hero.mover(0, 1)
        elif hero_action == 3: self.hero.mover(-1, 0)
        elif hero_action == 4: self.hero.mover(1, 0)
        elif hero_action == 5: 
            self.hero.action("normal")
            if self.hero.grid_pos[0] == 1 and self.hero.grid_pos[1] == self.villain.grid_pos[1]:
                reward += 10 
                self.villain.hp -= 1
                self.villain.action("hit")
            else:
                reward -= 5 
        elif hero_action == 6: 
            if self.hero.empowered:
                self.hero.action("heavy")
                self.hero.empowered = False 
                if self.hero.grid_pos[0] == 1 and self.hero.grid_pos[1] == self.villain.grid_pos[1]:
                    reward += 50 
                    self.villain.hp -= 5
                    self.villain.action("hit")
                else:
                    reward -= 5 
            else:
                reward -= 5 

        is_in_danger_now = list(self.hero.grid_pos) in self.villain.danger_tiles
        if was_in_danger and not is_in_danger_now:
            reward += 5

        dmg, hit = self.villain.execute(self.hero)
        
        if hit:
            self.hero.hp -= dmg
            self.hero.action("hit")
            if dmg > 1:
                reward -= 30 
            else:
                reward -= 10 
        
        return reward

    def step(self):
        self.agent.turn += 1 
        self.villain.future()
        state = self.agent.status(self.hero, self.villain)
        
        self.ui_cached_state = state
        if state in self.agent.qtable:
            self.ui_cached_qvalues = self.agent.qtable[state]
        else:
            self.ui_cached_qvalues = [0.0] * 7
        
        action = self.agent.action(state)
        self.last_action = action
        reward = self.resolve(action)
        
        next_state = self.agent.status(self.hero, self.villain)
        
        done = False
        if self.hero.hp <= 0:
            reward -= 50 
            self.hero.action("death")
            done = True
        
        elif self.villain.hp <= 0:
            reward += 100 
            self.villain.action("death")
            done = True
            
            self.victory = True
            self.agent.regression += 1
            self.hero.state = "idle"
            self.hero.image = self.hero.idle_frames[0]
            self.agent.save()
            
        self.agent.learn(state, action, reward, next_state)
        self.score += reward
        
        if done:
            self.game_over_wait = True

    def reset(self):
        self.agent.regression += 1
        self.score = 0
        self.hero.hp = self.hero.max_hp
        self.villain.hp = self.villain.max_hp
        self.hero.state = "idle"
        self.villain.state = "idle"
        self.hero.empowered = False
        self.hero.grid_pos = [0, 1]
        self.villain.grid_pos = [2, 1]
        self.villain.is_charged = False
        self.villain.charge_turns = 0
        self.villain.danger_tiles = []
        self.villain.intention = 0
        self.villain.next_move_dir = 0
        
        h_x = self.hero.grid_origin[0] + (self.hero.grid_pos[0] * self.hero.tile_size[0])
        h_y = self.hero.grid_origin[1] + (self.hero.grid_pos[1] * self.hero.tile_size[1])
        self.hero.rect.topleft = (h_x, h_y)
        self.hero.current_pixel_pos = pygame.math.Vector2(h_x, h_y)
        self.hero.target_pixel_pos = pygame.math.Vector2(h_x, h_y)
        
        v_x = self.villain.grid_origin[0] + (self.villain.grid_pos[0] * self.villain.tile_size[0]) + self.villain.render_offset.x
        v_y = self.villain.grid_origin[1] + (self.villain.grid_pos[1] * self.villain.tile_size[1]) + self.villain.render_offset.y
        
        self.villain.rect.topleft = (int(v_x), int(v_y))
        self.villain.current_pixel_pos = pygame.math.Vector2(v_x, v_y)
        self.villain.target_pixel_pos = pygame.math.Vector2(v_x, v_y)

        self.hero.animation_finished = False
        self.villain.animation_finished = False
        self.game_over_wait = False
        
        reset_state = self.agent.status(self.hero, self.villain)
        self.ui_cached_state = reset_state
        if reset_state in self.agent.qtable:
            self.ui_cached_qvalues = self.agent.qtable[reset_state]
        else:
            self.ui_cached_qvalues = [0.0] * 7
        
    def update(self):
        if self.victory:
            return

        if self.game_over_wait:
            if self.hero.state == "death" and self.hero.animation_finished:
                self.reset()
            return 

        current_time = pygame.time.get_ticks()
        if current_time - self.last_step_time >= (self.turn_delay * 1000):
            if self.hero.state != "death" and self.villain.state != "death":
                self.step()
            self.last_step_time = current_time



pygame.init()
pygame.display.set_caption("Infinite Time Regressor Knight")
screen = pygame.display.set_mode((850, 450)) 
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 18)
header_font = pygame.font.SysFont("Arial", 22, bold = True)
victory_font = pygame.font.SysFont("Arial", 40, bold=True)

hero = Hero()
villain = Villain()
agent = Q_Matrix()
gm = GameMaster(hero, villain, agent) 

main_group = pygame.sprite.Group()
main_group.add(hero)
main_group.add(villain)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((30, 30, 30))    

    gm.update()
    
    origin_x, origin_y = 50, 50
    tile_w, tile_h = 100, 100    

    for col in range(3): 
        for row in range(3):
            rect_x = origin_x + (col * tile_w)
            rect_y = origin_y + (row * tile_h)
            
            is_danger = [col, row] in villain.danger_tiles and not gm.victory
            
            if is_danger:
                color = (255, 0, 0)
                thickness = 4
            else:
                color = (50, 50, 100) if col < 2 else (100, 50, 50)
                thickness = 2            
            
            tile_rect = (rect_x + 65, rect_y + 100, 60, 30)
            pygame.draw.rect(screen, color, tile_rect, thickness) 
            
            if hero.empowered and hero.grid_pos == [col, row]:
                 pygame.draw.rect(screen, (255, 255, 0), (rect_x + 70, rect_y + 105, 50, 20), 3)

            if villain.is_charged and villain.grid_pos == [col, row]:
                 pygame.draw.rect(screen, (200, 0, 200), (rect_x + 70, rect_y + 105, 50, 20), 5)
            
    main_group.update()
    main_group.draw(screen)
    
    pygame.draw.rect(screen, (20, 20, 20), (500, 0, 350, 600))
    pygame.draw.line(screen, (100, 100, 100), (500, 0), (500, 600), 2)

    current_state = gm.ui_cached_state
    q_vals = gm.ui_cached_qvalues
    max_val = max(q_vals)
    
    ui_x = 520
    ui_y = 50
    
    screen.blit(header_font.render("Infinite Time Regressor Knight", True, (255, 255, 255)), (ui_x, 20))
    
    s_text = f"Hero Position: [{current_state[0]}, {current_state[1]}] | Villain Position: [2, {current_state[2]}]"
    screen.blit(font.render(s_text, True, (150, 150, 150)), (ui_x, ui_y))
    ui_y += 25
    screen.blit(font.render(f"Villain Intent: {['Wait', 'Move', 'Normal Attack', 'Charging', 'Heavy Attack'][villain.intention]}", True, (255, 100, 255)), (ui_x, ui_y))
    ui_y += 25
    screen.blit(font.render("Hero Actions Q Values: ", True, (150, 150, 150)), (ui_x, ui_y))
    ui_y += 30
    
    for i, act_name in enumerate(["Wait", "Up", "Down", "Left", "Right", "Normal Attack", "Heavy Attack"]):
        val = q_vals[i]
        
        if val == max_val and val != 0:
            color = (0, 255, 0)
            prefix = ">> "
        elif val < 0:
            color = (255, 100, 100)
            prefix = "   "
        else:
            color = (200, 200, 200)
            prefix = "   "
            
        text = f"{prefix}{act_name}: {val:.2f}"
        screen.blit(font.render(text, True, color), (ui_x, ui_y))
        ui_y += 25

    ui_y += 20
    pygame.draw.line(screen, (100, 100, 100), (510, ui_y), (850, ui_y), 1)
    ui_y += 20
    
    screen.blit(font.render(f"Total Turns: {agent.turn}", True, (255, 255, 255)), (ui_x, ui_y))
    ui_y += 25
    screen.blit(font.render(f"Regressions: {agent.regression}", True, (255, 255, 255)), (ui_x, ui_y))
    ui_y += 25
    screen.blit(font.render(f"Hero HP: {hero.hp}/{hero.max_hp} | Villain HP: {villain.hp}/{villain.max_hp}", True, (255, 255, 255)), (ui_x, ui_y))
    
    
    if gm.victory:
        screen.blit(victory_font.render("VICTORY!", True, (255, 215, 0)), (175, 50))
        
    pygame.display.flip()
    clock.tick(60)

pygame.quit()