import math

def force(mass, acceleration):
    return mass * acceleration

def kinetic_energy(mass, velocity):
    return 0.5 * mass * velocity**2

def potential_energy(mass, height):
    return mass * 9.81 * height

def circle_area(radius):
    return math.pi * radius**2

def velocity(distance, time):
    return distance / time

def density(mass, volume):
    return mass / volume

def momentum(mass, velocity):
    return mass * velocity

def pressure(force, area):
    return force / area

if __name__ == "__main__":
    print("Engineering Study Toolkit")
    print("Force:", force(10, 5), "N")
    print("Kinetic energy:", kinetic_energy(5, 10), "J")
