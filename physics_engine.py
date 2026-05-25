from dataclasses import dataclass, field

"""
Units:
    This class expects all units as real-world SI units i.e. time in seconds, distance in metres, masses in kg.
    1 metre = 1 pixel 
"""
@dataclass 
class PlaneteryObject:
    #! 1 metre = 1 pixel in our simulation, so we can use real-world values for mass, density, etc.
    name: str 
    mass: float 
    color: tuple[int, int, int]
    density: float
    radius: float 
    coefficent_of_restitution: float
    position: tuple[float, float]
    velocity: tuple[float, float]
    net_force: tuple[float, float] = (0.0, 0.0)  # Initialize net force to zero
    trail: list = field(default_factory=list)  # List of (position, timestamp) tuples for trail

class PhysicsEngine:
    def __init__(self, objects: list[PlaneteryObject]):
        self.objects = objects

    def add_object(self, obj: PlaneteryObject):
        self.objects.append(obj)
    
    def remove_object(self, obj: PlaneteryObject):
        self.objects.remove(obj)

    def tick(self, dt: float):
        self._calculate_net_gravitational_forces()
        self._update_velocities(dt)
        self._update_positions(dt)

    def _update_velocities(self, dt: float): 
        for obj in self.objects:
            # Update velocity based on net force and mass (F = ma => a = F/m)
            acceleration = (obj.net_force[0] / obj.mass, obj.net_force[1] / obj.mass)
            obj.velocity = (obj.velocity[0] + acceleration[0] * dt,
                            obj.velocity[1] + acceleration[1] * dt)
    def _calculate_net_gravitational_forces(self):
        # Reset net forces
        for obj in self.objects:
            obj.net_force = (0.0, 0.0)

        # Calculate net gravitational forces on each object
        for object in self.objects:
            for other in self.objects:
                if object != other:
                    force = self._calculate_gravitational_force(object, other)
                    object.net_force = (object.net_force[0] + force[0],
                                        object.net_force[1] + force[1])
                    
    def _calculate_gravitational_force(self, obj1: PlaneteryObject, obj2: PlaneteryObject) -> tuple[float, float]:
        # Calculate the gravitational force between two objects
        G = 3.67430e-3  # Gravitational constant
        dx = obj2.position[0] - obj1.position[0]
        dy = obj2.position[1] - obj1.position[1]
        distance_squared = dx**2 + dy**2 # because c^2 = a^2 + b^2! 
        
        if distance_squared == 0:
            return (0.0, 0.0)  # Avoid division by zero
        
        force_magnitude = G * obj1.mass * obj2.mass / distance_squared # Law of universal gravitation
        distance = distance_squared ** 0.5
        force_direction = (dx / distance, dy / distance)
        
        return (force_magnitude * force_direction[0], force_magnitude * force_direction[1])
    
    def _update_positions(self, dt: float):
        # NOTE: Call this method at the end of each update cycle to move objects based on their present velocities
        # Update position based on velocity
        for obj in self.objects:
            obj.position = (obj.position[0] + obj.velocity[0] * dt,
                            obj.position[1] + obj.velocity[1] * dt)