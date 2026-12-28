import numpy as np 
import plotly.express as px
import pandas as pd

###
#
# Model matematyczny: ( dv(t) / dt ) * m = Fc(t) - B * Av2(t) - m * g * sin L
#
###

simulation_length = 600 # s 
angle_of_inclination = 0 # {-1; 1}

force_gravity = 9.81 # m/s2

force_thrust = 0 # N (target velocity - current velocity)

speed_conversion = 1000/3600

speed_target = 90 * speed_conversion # km/h (m/s)

# car parameters
cross_section_area = 2 # m2 
force_thrust_max = 7000 # N 
force_thrust_min = -7000
vehicle_mass = 1000 # kg
frontal_drag_coefficient = 0.2
car_distance = 0
car_speed = 0

# dv(t)/dt * m = Fc(t) - B * Av2(t) - m * g * sin L

kp = 1
TI = 1
err_sum = 0

def speed_control(car_speed, speed_target, sample_time):
    global err_sum
    err = (speed_target - car_speed)
    err_sum += err
    u_pi = kp * ( err + sample_time/TI * err_sum)
    u_pi = min(u_pi, force_thrust_max)
    u_pi = max(u_pi, force_thrust_min)
    return u_pi;

def car_update(sample_time):
    global car_speed
    global car_distance
    force_thrust = speed_control(car_speed, speed_target, sample_time)
    # acceleration
    air_resistance = frontal_drag_coefficient * cross_section_area * (car_speed ** 2)
    #print(air_resistance / vehicle_mass);
    acceleration = ( force_thrust - air_resistance - (vehicle_mass * force_gravity * angle_of_inclination) ) / vehicle_mass
    # change in speed
    delta_speed = acceleration * sample_time
    car_speed += delta_speed
    # change in distance
    delta_distance = car_speed * sample_time
    car_distance += delta_distance
    return;

if __name__ == "__main__":
    dt = 0.1
    data_x = []
    data_y = []
    for t in np.arange(0, simulation_length, dt):
        car_update(dt);
        data_x.append(car_distance)
        data_y.append(car_speed / speed_conversion)
        #print(car_distance, "m ", car_speed / speed_conversion, "km/h ", err_sum);

    data = {
        "m": data_x,
        "km/h": data_y
    }

    df = pd.DataFrame(data)

    fig = px.line(data_frame=df, x="m", y="km/h", title="cruise control")
    print(fig)
    fig.show()
