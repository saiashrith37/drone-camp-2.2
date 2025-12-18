import pybullet as p 
import time
import os

base_path = r"d:\AI\amc\week 2\project 2.2"
try:
    physics_id = p.connect(p.GUI)
    p.setGravity(0, 0, -9.81)
    plane = p.loadURDF(os.path.join(base_path, "plane.urdf"))
    line = p.loadURDF(os.path.join(base_path, "line.urdf"), [0,0,0])
    carPos = [0, 2, 0]
    chassis_shape = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.4, 0.2, 0.1])
    car = p.createMultiBody(2.0, chassis_shape, -1, carPos)
    p.changeVisualShape(car, -1, rgbaColor=[1,0,0,1])  
    p.stepSimulation()
    print(" 1. CLICK INSIDE PyBullet window")
    print(" 2. Press ENTER here to START the PID controller...")  
    input()
    Kp = 25.0 
    steps = 0

    while True:
        pos, _ = p.getBasePositionAndOrientation(car)
        x, y, z = pos
        error = y
        lateral_force = -Kp * error * 10  
        forward_force = 10 
        p.applyExternalForce(car, -1, [forward_force, lateral_force, 0], pos, p.WORLD_FRAME)
        steps += 1

        if steps % 50 == 0:
            print(f"Step {steps}: ({x:.1f}, {y:.3f}) | Error: {error:.3f}")
        p.stepSimulation()
        time.sleep(1/240.0)

except Exception as e:
    print(f"ERROR: {e}")
finally:
    print("\n Press Ctrl+C to stop, then ENTER to close...")
    
    try:
        input()
    except:
        pass
    try:
        p.disconnect()
    except:
        pass