import random


class elevator: 
    def generate_actions(self, amount):
        actions = []
        for _ in range(amount): 
            while True:
                direction = random.choice([1, -1])
                textdir = "ner" if direction < 0 else "upp"
                at_floor = random.randint(0, 10)
                travel_distance = random.randint(1, 9)
                to_floor = at_floor + (travel_distance * direction)
                
                if 0 <= to_floor <= 10:
                    break 
            actions.append([at_floor, textdir])
        return actions 

    def update_highest_floor(self):
        self.highest_floor = -1
        for action in self.pendingactions:
            if action[0] > self.highest_floor:
                self.highest_floor = action[0]

    def numpad_press(self, to_floor):
        if to_floor > self.current_floor:
            self.pendingactions.append([to_floor, "upp"])
            self.log(f"Beställd våning {to_floor} (upp)")
            if to_floor > self.highest_floor:
                self.highest_floor = to_floor
        elif to_floor < self.current_floor:
            self.pendingactions.append([to_floor, "ner"])
            self.log(f"Beställd våning {to_floor} (ner)")
        else:
            self.log("Du är redan på den våningen.")
            
        self.update_ui_state()
    
    def list_items(self):
        self.log(f"{self.pendingactions}")

    def step_simulation(self):
        if not self.pendingactions:
            self.log("Klart! Inga fler väntande åtgärder.")
            return

        #utför ett steg
        if self.direction == "upp":
            if self.current_floor < self.highest_floor:
                self.current_floor += 1
                self.log(f"Nu på våning {self.current_floor}")
        
        elif self.direction == "ner":
            if self.current_floor > 0: # Säkerhetsspärr för bottenvåningen
                self.current_floor -= 1
                self.log(f"Nu på våning {self.current_floor}")

        #kolla om någon ska av/på på nuvarande våning
        actions_to_remove = []
        for action in self.pendingactions:
            floor_waiting = action[0]
            req_direction = action[1]
            
            if floor_waiting == self.current_floor and req_direction == self.direction:
                self.log(f"-- Person gick på/av hissen på våning {self.current_floor} ({self.direction}) --")
                actions_to_remove.append(action)
                
        for action in actions_to_remove:
            self.pendingactions.remove(action)


        #vänd logik
        if self.current_floor >= self.highest_floor and self.direction == "upp":
            self.direction = "ner"
            self.highest_floor = -1
        
        #om vi åker ner men når botten (eller det inte finns fler requests nedåt)
        if self.current_floor == 0 and self.direction == "ner":
            self.direction = "upp"

        self.draw_elevator()
        self.update_ui_state()