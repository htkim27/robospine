### PickPlaceCounterToStove (205 steps)
Scene: A silver frying pan sat on the stove ahead, and a mushroom (measured about 6 cm long, 3 cm high) lay on a plate on the counter to its right, about 0.38 m from the pan. From the start pose the mushroom had no depth readings; after a base move to the right, both could be measured and reached without driving again.
Key: The mushroom was grasped at a wrist-camera-corrected spot, released low over the pan centre, and the hand then moved well away. Success did not come at release or after the 14 cm rise straight up, but 11 steps into the home move that followed.
1. Drive the base sideways to the right, then measure the mushroom and pan.
   before: Base at its start pose, heading 0, hand empty. -0.35: metres sideways, negative is right, towards the mushroom, which was outlined only in the right camera.
   code:
       d = robot.drive(0, -0.35, 0)
       mush = robot.measure('mushroom')
       pan = robot.measure('silver frying pan')
   after: Base at (0, -0.358). Mushroom centre (0.351, -0.590, 0.952), resting on z 0.938; pan centre (0.371, -0.213, 0.967), on z 0.958. (step 28)
   why: From the start pose, measuring the mushroom failed for lack of depth.
2. Hover open over the mushroom and correct its x, y from the wrist picture.
   before: Base stays put from here on. mx, my: measured mushroom centre; 0.12: 12 cm above its top; yaw: its measured grip_yaw (36°); grip=0.8: fingers mostly open; z=mush.center[2]: the mushroom's measured mid-height.
   code:
       m1 = robot.goto((mx, my, mush.top + 0.12), pitch=90, yaw=mush.grip_yaw, grip=0.8)
       ms = robot.find('wrist', 'mushroom')
       m = ms[0]
       spot = robot.to_world('wrist', m.centroid, z=mush.center[2])
   after: Hand at (0.350, -0.587, 1.092), pointing down. Corrected spot (0.363, -0.596), about 1.3 cm from the first measurement. (step 59)
   why: Measuring again from the hover failed for lack of depth; the first measurement came from the wrist view only, with a warning that its centre could be off.
3. Align over the corrected spot, go straight down and close lightly.
   before: Hand open above the mushroom. sx, sy: the corrected spot; 1.05: about 8 cm above the mushroom top; mush.on_z: height of the surface under it (0.938); yaw 36: its grip_yaw.
   code:
       sx, sy, _ = spot.xyz
       m_align = robot.goto((sx, sy, 1.05), pitch=90, yaw=36)
       m_down = robot.goto((sx, sy, mush.on_z), pitch=90, yaw=36)
       g = robot.gripper('light')
   after: Hand at z 0.943; gripper reports holding something about 5.2 cm wide. (step 96)
4. Lift straight up and carry level to above the pan centre.
   before: Mushroom held at the plate. px, py: measured pan centre; 1.12: about 15 cm above the mushroom top and 14 cm above the pan top.
   code:
       px, py, _ = pan.center
       m_up = robot.goto((sx, sy, 1.12), pitch=90, yaw=36)
       m_over = robot.goto((px, py, 1.12), pitch=90, yaw=36)
   after: Hand at (0.370, -0.220, 1.119), over the pan. (step 152)
5. Lower into the pan and open the gripper.
   before: Hand with mushroom above the pan centre. pan.on_z + 0.04: 4 cm above the surface the pan stands on (0.958).
   code:
       m_place = robot.goto((px, py, pan.on_z + 0.04), pitch=90, yaw=36)
       g2 = robot.gripper('open')
   after: Hand at (0.369, -0.214, 1.003), gripper fully open; episode still running. (step 176)
6. Rise straight up, then send the arm home.
   before: Open hand in the pan, mushroom released. 1.15: about 17 cm above the pan top.
   code:
       m_clear = robot.goto((px, py, 1.15), pitch=90, yaw=36)
       h = robot.home()
   after: The rise ended at z 1.144 at step 194 with the episode still running; success came during the home move. (step 205)
   why: Release and the straight rise alone had not ended the episode.
