### PickPlaceCounterToStove (236 steps)
Scene: The garlic (about 4.5 cm) lay on a plate on the counter, about 0.6 m to the left of the pan and nearer the robot (x 0.43). The pan sat on a stove burner at x 0.77, too far for a vertical gripper with the base at x 0.
Key: Tilting the gripper to pitch 60 made the pan reachable without driving forward, so the garlic could be released 4 cm above the pan's measured top. Success did not come at the release or during the 15 cm lift, but 12 steps into the homing move, as the arm withdrew.
1. Drive sideways to stand in front of the plate.
   before: Base at (0, 0), hand empty, pan already measured at (0.768, 0.105), top 0.948. 0.6: metres to the left, roughly the plate's sideways offset (garlic later measured at y 0.727).
   code:
       d = robot.drive(0, 0.6, 0)
   after: Base at (0.000, 0.608), heading 0; the garlic is now measurable at (0.430, 0.727), top 1.002, resting on z 0.960. (step 40)
   why: From the start pose the garlic was outlined only in the left camera and had no depth, so it could not be measured.
2. Move the open gripper above the garlic and measure it again.
   before: Base in front of the plate, hand empty. gx, gy: measured garlic centre; 0.10: 10 cm above its top; pitch 90: pointing straight down.
   code:
       m1 = robot.goto((gx, gy, garlic.top + 0.10), pitch=90, yaw=0, grip='open')
       g2 = robot.measure(garlic)
       gx, gy, gz = g2.center
   after: Hand at (0.427, 0.725, 1.108); garlic refined to (0.431, 0.721), top 0.999. (step 69)
3. Descend, close with a light grip and lift.
   before: Open hand about 10 cm above the garlic. gx, gy: remeasured centre; grasp_z: the lower of 2.2 cm below the garlic's top and 1.5 cm above the surface it rests on (here 0.975); 0.15: lift in metres.
   code:
       grasp_z = min(g2.top - 0.022, g2.on_z + 0.015)
       m2 = robot.goto((gx, gy, grasp_z), pitch=90, yaw=0)
       g = robot.gripper('light')
       m3 = robot.goto(by=(0, 0, 0.15))
   after: Grip reported holding, fingers set at 4.8 cm; hand at (0.430, 0.721, 1.120). (step 118)
4. Drive sideways to stand in front of the pan with the garlic held.
   before: Base at (0, 0.608), garlic lifted. 0.0: same x as before; 0.10: the pan's measured y (0.105), rounded.
   code:
       d = robot.drive(to=(0.0, 0.10), heading=0)
   after: Base at (0.000, 0.092), heading 0, pan straight ahead at x 0.768. (step 154)
5. Move over the pan with the gripper tilted, then lower.
   before: Base in front of the pan, garlic held. px, py: pan centre measured at the start; 0.12 and 0.04: metres above the pan's top; chosen_pitch: 60, the first of 60, 45, 30 for which dry runs reached both points.
   code:
       above_pan = (px, py, pan.top + 0.12)
       drop_pan = (px, py, pan.top + 0.04)
       print("Move above:", robot.goto(above_pan, pitch=chosen_pitch, yaw=0))
       print("Move drop:", robot.goto(drop_pan, pitch=chosen_pitch, yaw=0))
   after: Hand at (0.767, 0.105, 0.993), pitch 60, over the pan centre. (step 200)
   why: At pitch 90 dry runs found both points unreachable from this base position: the arm would be nearly straight.
6. Open the gripper, lift, and send the arm home.
   before: Garlic held about 4 cm above the pan's top at its centre. 0.15: lift in metres.
   code:
       print("Open:", robot.gripper('open'))
       print("Lift:", robot.goto(by=(0, 0, 0.15)))
       print("Home:", robot.home())
   after: Gripper open at step 207, hand lifted to z 1.132 at step 224; success reported during the homing move. (step 236)
