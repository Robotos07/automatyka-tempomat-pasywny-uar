import numpy as np 

###
#
# Model matematyczny: ( dv(t) / dt ) * m = Fc(t) - B * Av2(t) - m * g * sin L
#           przyspieszenie * masa = siła ciągu - współczynnik oporów dynamicznych - siła ciężkości
#
###

simulation_length = 3600 # s 
angle_of_inclination = 0 # {-1; 1}

force_gravity = 9.81 # m/s2

force_thrust = 0 # N (target velocity - current velocity)

speed_conversion = 1000/3600

speed_target = 90 * speed_conversion # km/h (m/s)

# car parameters
cross_section_area = 2 # m2 
force_thrust_max = 7000 # N 
force_thrust_min = 0
vehicle_mass = 1000 # kg
frontal_drag_coefficient = 0.2
car_distance = 0
car_speed = 0

# dv(t)/dt * m = Fc(t) - B * Av2(t) - m * g * sin L

P = 10
I = 0.15
KI = 0

def speed_control(car_speed, speed_target, delta_t):
    global KI
    KP = (speed_target - car_speed) * P
    KI += (speed_target - car_speed) * I * delta_t
    force_thrust = KP + KI
    force_thrust = min(force_thrust, force_thrust_max)
    force_thrust = max(force_thrust, force_thrust_min)
    return force_thrust;

def car_update(delta_t):
    global car_speed
    global car_distance
    force_thrust = speed_control(car_speed, speed_target, delta_t)
    # acceleration
    air_resistance = frontal_drag_coefficient * cross_section_area * (car_speed ** 2)
    #print(air_resistance / vehicle_mass);
    acceleration = ( force_thrust - air_resistance - (vehicle_mass * force_gravity * angle_of_inclination) ) / vehicle_mass
    # change in speed
    delta_speed = acceleration * delta_t
    car_speed += delta_speed
    # change in distance
    delta_distance = car_speed * delta_t
    car_distance += delta_distance
    return;

dt = 0.1


if __name__ == "__main__":
    for t in np.arange(0, 3600, dt):
        car_update(dt);
        print(car_distance, car_speed / speed_conversion, KI);