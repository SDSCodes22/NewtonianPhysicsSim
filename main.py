# PyGame boilerplate code
from math import sqrt
import pygame
import sys
import random
from input_box import InputBox
# Initialize PyGame
pygame.init()

# Set up the display
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Newtonian Physics Simulation")

# Init physics engine 
from physics_engine import PhysicsEngine, PlaneteryObject
physics_engine = PhysicsEngine([])
# Init input box
input_box = InputBox(screen)
# Init drag detector
from drag_detector import DragDetector
drag_detector = DragDetector()

# Trail constants
TRAIL_MAX_AGE = 10.0  # Trail fades over 10 seconds
TRAIL_UPDATE_INTERVAL = 0.05  # Add to trail every 50ms

# Function to get a darker version of a color
def darken_color(color, factor=0.6):
    return (int(color[0] * factor), int(color[1] * factor), int(color[2] * factor))

# Function to draw velocity vector arrows
def draw_arrow(position, velocity, color):
    arrow_scale = 10  # Scale factor for arrow visibility
    arrow_end = (
        position[0] + velocity[0] * arrow_scale,
        position[1] + velocity[1] * arrow_scale
    )
    
    # Draw arrow shaft
    pygame.draw.line(screen, color, position, arrow_end, 2)
    
    # Draw arrowhead
    if velocity[0] != 0 or velocity[1] != 0:
        arrow_length = sqrt(velocity[0]**2 + velocity[1]**2) * arrow_scale
        if arrow_length > 0:
            # Normalize velocity for arrowhead calculation
            vx_norm = velocity[0] / sqrt(velocity[0]**2 + velocity[1]**2)
            vy_norm = velocity[1] / sqrt(velocity[0]**2 + velocity[1]**2)
            
            # Arrowhead points
            arrowhead_size = 10
            angle_offset = 0.4
            
            point1 = (
                arrow_end[0] - vx_norm * arrowhead_size - vy_norm * arrowhead_size * angle_offset,
                arrow_end[1] - vy_norm * arrowhead_size + vx_norm * arrowhead_size * angle_offset
            )
            point2 = (
                arrow_end[0] - vx_norm * arrowhead_size + vy_norm * arrowhead_size * angle_offset,
                arrow_end[1] - vy_norm * arrowhead_size - vx_norm * arrowhead_size * angle_offset
            )
            
            pygame.draw.polygon(screen, color, [arrow_end, point1, point2])

# Function to draw trail
def draw_trail(obj):
    dark_color = darken_color(obj.color)
    current_time = pygame.time.get_ticks() / 1000.0  # Convert to seconds
    
    for i in range(len(obj.trail) - 1):
        pos, timestamp = obj.trail[i]
        age = current_time - timestamp
        
        # Calculate alpha (fade effect)
        alpha = max(0, 1.0 - (age / TRAIL_MAX_AGE))
        
        if alpha > 0:
            next_pos, _ = obj.trail[i + 1]
            # Create a surface with alpha for the line
            faded_color = (int(dark_color[0] * alpha), int(dark_color[1] * alpha), int(dark_color[2] * alpha))
            pygame.draw.line(screen, faded_color, pos, next_pos, 2)

# Main game loop
running = True
simulation_running = True
# Init clock for controlling frame rate
clock = pygame.time.Clock()
last_trail_update = pygame.time.get_ticks() / 1000.0

# Main loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                simulation_running = not simulation_running
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # Left click
            # Prompt for user input
            def callback(mass):
                physics_engine.add_object(PlaneteryObject(
                    name=f"Object{len(physics_engine.objects) + 1}",
                    mass=float(mass),
                    color=(random.randint(50, 255), random.randint(50, 255), random.randint(50, 255)),
                    density=1.0,
                    radius=sqrt((float(mass)) / (3.14159 * 1.0)) / 100,  # Assuming density = 1 for radius calculation,
                    coefficent_of_restitution=0.5,
                    position=event.pos,
                    velocity=(0.0, 0.0)
                ))
                print(f"Added object with mass {mass} at position {event.pos}, objects: {len(physics_engine.objects)}")
            input_box.get_input("Enter mass", callback)
        # Handle drag events for velocity input
        result = drag_detector.handle_event(event)
        if result:
            start_pos, end_pos = result
            velocity = (start_pos[0] - end_pos[0], start_pos[1] - end_pos[1])
            # Find the closest object to the start_pos and set its velocity 
            closest_object = min(physics_engine.objects, key=lambda obj: sqrt((obj.position[0] - start_pos[0]) ** 2 + (obj.position[1] - start_pos[1]) ** 2))
            if closest_object:
                closest_object.velocity = velocity
                print(f"Set velocity {velocity} for object {closest_object.name}")
    # Fill the background with near-black
    screen.fill((10, 10, 10))
    # Update physics engine
    if simulation_running:
        physics_engine.tick(clock.get_time() / 1000)  # Update with a fixed time step + convert to seconds
    
    # Update trail points
    current_time = pygame.time.get_ticks() / 1000.0
    if current_time - last_trail_update >= TRAIL_UPDATE_INTERVAL:
        for obj in physics_engine.objects:
            # Add current position to trail
            obj.trail.append((obj.position, current_time))
            
            # Remove old trail points (older than TRAIL_MAX_AGE)
            obj.trail = [(pos, ts) for pos, ts in obj.trail if current_time - ts <= TRAIL_MAX_AGE]
        
        last_trail_update = current_time
    
    # Draw trails
    for obj in physics_engine.objects:
        draw_trail(obj)
    
    # Draw objects
    for obj in physics_engine.objects:
        pygame.draw.circle(screen, obj.color, (int(obj.position[0]), int(obj.position[1])), int(obj.radius))
        
        # Draw velocity vector arrow
        draw_arrow(obj.position, (obj.velocity[0] / 10, obj.velocity[1] / 10), (255, 255, 255))
        
        print(f"Object {obj.name} at position {obj.position} with velocity {obj.velocity}")
    
    
    # Update the display
    pygame.display.flip()
    # Cap the frame rate
    clock.tick(60) 

# Quit PyGame
pygame.quit()
