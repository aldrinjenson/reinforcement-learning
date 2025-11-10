# source: https://github.com/TheAILearner/Snake-Game-using-OpenCV-Python/blob/master/snake_game_using_opencv.ipynb
import numpy as np
import cv2
import random


class SnakeGame:
    """
    Snake Game implementation using OpenCV.
    
    Actions:
        0: Left
        1: Right
        2: Down
        3: Up
    """
    
    def __init__(self):
        """Initialize the game with default settings."""
        self.width = 500
        self.height = 500
        self.grid_size = 10
        self.img = None
        self.snake_position = None
        self.apple_position = None
        self.score = None
        self.prev_button_direction = None
        self.button_direction = None
        self.snake_head = None
        self.done = False
        
    def reset(self):
        """
        Reset the game to initial state.
        
        Returns:
            dict: Initial game state with keys 'snake_position', 'apple_position', 
                  'score', 'snake_head', 'prev_button_direction'
        """
        self.img = np.zeros((self.height, self.width, 3), dtype='uint8')
        # Initial Snake position - starts with 3 segments in the middle
        self.snake_position = [[250, 250], [240, 250], [230, 250]]
        self.apple_position = [random.randrange(1, 50) * 10, random.randrange(1, 50) * 10]
        self.score = 0
        self.prev_button_direction = 1  # Start moving right
        self.button_direction = 1
        self.snake_head = [250, 250]
        self.done = False
        
        return self.get_state()
    
    def get_state(self):
        """
        Get current game state.
        
        Returns:
            dict: Current game state
        """
        return {
            'snake_position': self.snake_position,
            'apple_position': self.apple_position,
            'score': self.score,
            'snake_head': self.snake_head,
            'prev_button_direction': self.prev_button_direction,
            'done': self.done
        }
    
    def collision_with_apple(self):
        """
        Check collision with apple and update score.
        
        Returns:
            bool: True if apple was eaten, False otherwise
        """
        if self.snake_head == self.apple_position:
            self.apple_position = [random.randrange(1, 50) * 10, random.randrange(1, 50) * 10]
            self.score += 1
            return True
        return False
    
    def collision_with_boundaries(self):
        """
        Check if snake head collided with boundaries.
        
        Returns:
            bool: True if collision occurred, False otherwise
        """
        if (self.snake_head[0] >= self.width or self.snake_head[0] < 0 or 
            self.snake_head[1] >= self.height or self.snake_head[1] < 0):
            return True
        return False
    
    def collision_with_self(self):
        """
        Check if snake head collided with its body.
        
        Returns:
            bool: True if collision occurred, False otherwise
        """
        if self.snake_head in self.snake_position[1:]:
            return True
        return False
    
    def step(self, action):
        """
        Take one step in the game based on the action.
        
        Args:
            action (int): Action to take (0=Left, 1=Right, 2=Down, 3=Up)
            
        Returns:
            dict: Game state after the step
        """
        # Prevent reversing direction (can't go left if currently going right, etc.)
        if action == 0 and self.prev_button_direction != 1:  # Left
            self.button_direction = 0
        elif action == 1 and self.prev_button_direction != 0:  # Right
            self.button_direction = 1
        elif action == 2 and self.prev_button_direction != 3:  # Down
            self.button_direction = 2
        elif action == 3 and self.prev_button_direction != 2:  # Up
            self.button_direction = 3
        else:
            # Keep current direction if invalid action
            self.button_direction = self.button_direction
            
        self.prev_button_direction = self.button_direction
        
        # Change the head position based on the button direction
        if self.button_direction == 1:  # Right
            self.snake_head[0] += 10
        elif self.button_direction == 0:  # Left
            self.snake_head[0] -= 10
        elif self.button_direction == 2:  # Down
            self.snake_head[1] += 10
        elif self.button_direction == 3:  # Up
            self.snake_head[1] -= 10
        
        # Check if apple was eaten
        ate_apple = self.collision_with_apple()
        
        # Update snake position
        if ate_apple:
            # Increase snake length by not popping the tail
            self.snake_position.insert(0, list(self.snake_head))
        else:
            # Move snake by adding new head and removing tail
            self.snake_position.insert(0, list(self.snake_head))
            self.snake_position.pop()
        
        # Check for collisions (death conditions)
        if self.collision_with_boundaries() or self.collision_with_self():
            self.done = True
        
        return self.get_state()
    
    def render(self):
        """
        Render the game using OpenCV.
        """
        # Create black background
        self.img = np.zeros((self.height, self.width, 3), dtype='uint8')
        
        # Display Apple (red)
        cv2.rectangle(self.img, 
                     (self.apple_position[0], self.apple_position[1]),
                     (self.apple_position[0] + 10, self.apple_position[1] + 10),
                     (0, 0, 255), 3)
        
        # Display Snake (green)
        for position in self.snake_position:
            cv2.rectangle(self.img,
                         (position[0], position[1]),
                         (position[0] + 10, position[1] + 10),
                         (0, 255, 0), 3)
        
        # Show the image
        cv2.imshow('Snake Game', self.img)
        cv2.waitKey(1)
    
    def render_game_over(self):
        """
        Render game over screen with final score.
        """
        font = cv2.FONT_HERSHEY_SIMPLEX
        self.img = np.zeros((self.height, self.width, 3), dtype='uint8')
        cv2.putText(self.img, 
                   'Your Score is {}'.format(self.score),
                   (140, 250), font, 1, (255, 255, 255), 2, cv2.LINE_AA)
        cv2.imshow('Snake Game', self.img)
        cv2.waitKey(2000)  # Show for 2 seconds
    
    def close(self):
        """
        Clean up OpenCV windows.
        """
        cv2.destroyAllWindows()


# Demo: Play the game manually (optional)
if __name__ == "__main__":
    import time
    
    game = SnakeGame()
    game.reset()
    
    while not game.done:
        game.render()
        
        # Takes step after fixed time
        t_end = time.time() + 0.05
        k = -1
        while time.time() < t_end:
            if k == -1:
                k = cv2.waitKey(1)
            else:
                continue
        
        # Map keyboard input to actions
        # 0-Left, 1-Right, 2-Down, 3-Up, q-Break
        # a-Left, d-Right, s-Down, w-Up
        action = None
        if k == ord('a'):
            action = 0  # Left
        elif k == ord('d'):
            action = 1  # Right
        elif k == ord('s'):
            action = 2  # Down
        elif k == ord('w'):
            action = 3  # Up
        elif k == ord('q'):
            break
        else:
            # Continue in current direction
            action = game.prev_button_direction
        
        game.step(action)
    
    game.render_game_over()
    game.close()
