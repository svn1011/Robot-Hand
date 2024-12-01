import pygame

# Initialize pygame
pygame.init()

# Initialize the joystick
pygame.joystick.init()
joystick = pygame.joystick.Joystick(0)  # Assuming one joystick connected
joystick.init()

print(f"Joystick name: {joystick.get_name()}")
print(f"Number of axes: {joystick.get_numaxes()}")
print(f"Number of buttons: {joystick.get_numbuttons()}")

try:
    while True:
        pygame.event.pump()  # Process event queue
        
        # Read axes values
        axis_x = joystick.get_axis(0)  # X-axis
        axis_y = joystick.get_axis(1)  # Y-axis
        print(f"X: {axis_x}, Y: {axis_y}")
        
        # Read button states
        button_0 = joystick.get_button(0)  # Button 0
        print(f"Button 0: {button_0}")
except KeyboardInterrupt:
    print("Exiting...")
finally:
    pygame.quit()