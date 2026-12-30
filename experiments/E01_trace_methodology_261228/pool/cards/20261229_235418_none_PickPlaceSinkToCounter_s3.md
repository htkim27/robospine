### PickPlaceSinkToCounter (207 steps)
Scene: The mango (about 5 cm long, 2.5 cm high) lay in the sink within arm's reach, resting on z 0.73. The blue plate was on the counter (z about 0.94), about 0.5 m to the robot's right; the plate itself gave no stereo depth.
Key: The mango was held lightly from above, the base was driven 0.36 m right so the arm could hover over the plate, and the mango was released about 3 cm above the plate plane. Success did not come at the release or the 11 cm lift, but during the following home() move, as the empty hand moved away.
1. Hover open-handed above the mango and measure it again.
   before: Hand empty, base at its start pose. mx, my, mango.top: measured centre and top of the mango; 0.10: 10 cm above the top; gyaw: its measured grip yaw (54°).
   code:
       m1 = robot.goto((mx, my, mango.top + 0.10), pitch=90, yaw=gyaw, grip='open')
       mango2 = robot.measure(mango)
   after: Hand at z 0.860 above the mango; the new measurement moved the centre by about 8 mm and the grip yaw to 64°. (step 47)
2. Go straight down and close with a light grip.
   before: Open hand above the mango. mx2, my2, gyaw2: centre and grip yaw from the second measurement; grasp_z: the height of the surface the mango rests on (0.731), used because it is under 4 cm high.
   code:
       m2 = robot.goto((mx2, my2, grasp_z), pitch=90, yaw=gyaw2)
       g = robot.gripper('light')
   after: Hand stopped at z 0.739; grip reported holding, about 6.0 cm wide. (step 79)
3. Lift the mango straight up out of the sink.
   before: Mango held in the sink. mx2, my2, gyaw2: as at the grasp; 1.05: hand height about 10 cm above the counter (0.943).
   code:
           m3 = robot.goto((mx2, my2, 1.05), pitch=90, yaw=gyaw2)
   after: Hand at z 1.042 above the sink. (step 109)
4. Drive the base sideways toward the plate with the mango held up.
   before: Mango held at z 1.04, base at y 0, plate at y -0.66. -0.35: 35 cm to the right, about half the sideways distance to the plate.
   code:
           print('Drive:', robot.drive(0, -0.35, 0))
   after: Base at (0.000, -0.359), plate about 0.33 m ahead and 0.31 m to the right of it. (step 137)
   why: From the start pose the hover 12 cm over the plate was not reachable: the arm would be stretched almost straight.
5. Locate the plate from its pixel on a known height, move over it and lower.
   before: Mango held, base beside the plate. cx, cy: centroid of the plate's mask in the right picture; 0.953: counter height read at a pixel by the plate's edge (0.943) plus 1 cm; px, py, pz: the resulting spot; hover 12 cm, release 3 cm above it.
   code:
       plate_spot = robot.to_world('right', (cx, cy), z=0.953)
       px, py, pz = plate_spot.xyz
       print('Move over plate:', robot.goto((px, py, pz + 0.12), pitch=90))
       print('Lower:', robot.goto((px, py, pz + 0.03), pitch=90))
   after: Hand at (0.325, -0.664, 0.987) over the plate centre. (step 172)
   why: measure('blue plate') failed because the plate had no depth readings.
6. Open, lift straight up, then send the arm home.
   before: Mango held 3 cm above the plate plane. px, py, pz: the plate spot; 0.15: lift to 15 cm above it.
   code:
       print('Open:', robot.gripper('open'))
       print('Lift:', robot.goto((px, py, pz + 0.15), pitch=90))
       print('Home:', robot.home())
   after: Opened by step 179, lifted to z 1.097 by step 194; success was reported 13 steps into home(). (step 207)
   why: The episode was still running after the release and the lift; it ended only during home().
