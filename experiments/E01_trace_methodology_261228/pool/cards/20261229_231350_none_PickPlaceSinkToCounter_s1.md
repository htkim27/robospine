### PickPlaceSinkToCounter (271 steps)
Scene: A thin steak (8×4×0.7 cm) lay flat in the sink, about 0.7 m ahead of the base, with its underside 23 cm below the counter top. The plate stood on the counter 0.68 m to the right, out of arm's reach from the start position and without depth readings.
Key: The steak was gripped at its position measured from home, lifted out with the hand pulled back toward the robot, and released just above the plate after the base had driven sideways to it. Success did not come at the release or the 12 cm rise, but 13 steps into the move home, as the hand moved away.
1. Move the open gripper above the steak, pointing straight down.
   before: Arm at home, base at (0, 0), steak measured from there. x, y: steak centre; steak.on_z: height of the surface under it (0.689), plus 15 cm; yaw: the measured grip_yaw (-61°).
   code:
       x, y, z = steak.center
       yaw = steak.grip_yaw
       m1 = robot.goto((x, y, steak.on_z + 0.15), pitch=90, yaw=yaw, grip='open')
   after: Hand at (0.700, -0.183, 0.839), pitch 90, yaw -60. (step 60)
2. Descend to the surface under the steak and close with a light grip.
   before: Open hand 15 cm above the sink surface. x, y, yaw and steak.on_z still come from the measurement made at home.
   code:
       x, y, z = steak.center
       yaw = steak.grip_yaw
       m2 = robot.goto((x, y, steak.on_z), pitch=90, yaw=yaw)
       g = robot.gripper('light')
   after: Hand at (0.710, -0.184, 0.694), holding something about 6.7 cm wide. (step 98)
   why: Measuring again with the hand above the steak failed: no depth readings on it.
3. Lift out of the sink with the hand pulled back toward the robot.
   before: Steak held, hand at (0.658, -0.172, 0.841) after a blocked straight lift. 0.58: 8 cm nearer the base than the hand; -0.172: the hand's current y; 1.06: 14 cm above the counter (0.921); -61: the grip yaw.
   code:
       m_lift = robot.goto((0.58, -0.172, 1.06), pitch=90, yaw=-61)
   after: Hand at (0.580, -0.171, 1.050), clear of the sink. (step 155)
   why: Lifting straight up at the steak's x, y (0.71, -0.184) to 1.05 was BLOCKED at about 0.84: the arm pressed on something.
4. Locate the plate from its pixel and the counter height, then drive the base sideways level with it.
   before: Steak held at 1.05 m, base at (0, 0). (455, 330): the plate's pixel in the right picture; 0.921: counter height read at three pixels near the plate; px, py: x, y of plate_spot; dy: plate y minus base y.
   code:
       masks = robot.find('right', at=(455, 330))
       cx, cy = masks[0].centroid if masks else (455, 330)
       plate_spot = robot.to_world('right', (cx, cy), z=0.921)
       dy = py - robot.state().base[1]
       dr = robot.drive(0, dy, 0)
   after: Plate at (0.480, -0.680), base at (-0.001, -0.689), heading 0. Finger gap went from 6.7 to 6.3 cm. (step 200)
   why: Measuring the plate failed for lack of depth, and dry runs showed it out of reach from the first base position.
5. Move over the plate, lower and open the gripper.
   before: Base level with the plate, steak held. px, py: plate centre; 1.06: 14 cm above the counter; 0.945: 2.4 cm above the counter; yaw kept from the grip.
   code:
       m_over = robot.goto((px, py, 1.06), pitch=90, yaw=-61)
       m_down = robot.goto((px, py, 0.945), pitch=90, yaw=-61)
       g_open = robot.gripper('open')
   after: Gripper fully open at (0.478, -0.681, 0.950); episode not yet over. (step 242)
6. Raise the hand and send the arm home.
   before: Open hand at the plate. px, py: plate centre; 1.08: 16 cm above the counter.
   code:
       m_up = robot.goto((px, py, 1.08), pitch=90, yaw=-61)
       h = robot.home()
   after: Hand reached 1.074 at step 258 without success; success came during the move home. (step 271)
