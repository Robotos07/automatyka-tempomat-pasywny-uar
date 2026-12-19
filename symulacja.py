import numpy as np 

###
#
# Model matematyczny: ( dv(t) / dt ) * m = Fc(t) - B * Av2(t) - m * g * sin L
#           (Przyspieszenie/czas) * masa = siła ciągu - współczynnik oporów dynamicznych - siła ciężkości
#                             (prędkość zadana - prędkość zmierzona) (współczynnik oporu czołowego * powierzchnia czołowa pojazdu * przyspieszenie zmierzone)
# Parametry:
# prędkość zadana [v*], prędkość zmierzona [v], uchyb regulacji [v* - v] => Fc
#  
# Parametry pojazdu:
# Pole przekroju, maksymalna siła ciągu, masa pojazdu
# 
# Parametry regulatora:
# Wzmocnienie, czas zdwojenia, czas próbkowania
#
###

simulation_length = 3600 # s 
angle_of_inclination = 0 # {-1; 1}

force_gravity = 9.81 # m/s2

force_thrust = 0 # N (target velocity - current velocity
# Fc = 30 000W / 20 m/s = 1500N

# speed_conversion = 1000/3600 = 3,6 
speed_conversion = 1000/3600

speed_target = 90 * speed_conversion # km/h (m/s)
speed_measured = 0 * speed_conversion # km/h (m/s)

# car parameters
cross_section_area = 1.5 # m2 
force_thrust_max = 3000 # N 
force_thrust_min = 0
vehicle_mass = 1000 # kg
frontal_drag_coefficient = 0.2
car_distance = 0
car_speed = 0

# acceleration * vehicle_mass = force_thrust - (frontal_drag_coefficient * cross_section_area * speed_measured ** 2) - (vehicle_mass * force_gravity * angle_of_inclination)
# dv(t)/dt * m = Fc(t) - B * Av2(t) - m * g * sin L

P = 2
I = 1

def speed_control(car_speed, speed_target):
    KP = (speed_target - car_speed) * P
    force_thrust = min(KP, force_thrust_max)
    force_thrust = max(force_thrust, force_thrust_min)
    return force_thrust;

def car_update(delta_t):
    global car_speed
    global car_distance
    force_thrust = speed_control(car_speed, speed_target)
    # acceleration
    acceleration = ( force_thrust - (frontal_drag_coefficient * cross_section_area * (speed_measured ** 2)) - (vehicle_mass * force_gravity * angle_of_inclination) ) / vehicle_mass
    # change in speed
    delta_speed = acceleration * delta_t
    car_speed += delta_speed
    # change in distance
    delta_distance = car_speed * delta_t
    car_distance += delta_distance
    return;

dt = 0.1

for t in np.arange(0, 3600, dt):
    car_update(dt);
    print(car_distance, car_speed / speed_conversion);