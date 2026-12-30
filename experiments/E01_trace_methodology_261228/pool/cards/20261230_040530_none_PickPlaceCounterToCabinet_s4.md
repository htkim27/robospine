### PickPlaceCounterToCabinet (257 steps)
Scene: A sponge (9.6×4.6×1.8 cm) lay flat on the counter (surface z 0.926). The wall cabinet's doors were already open, its shelf at z about 1.415, and both were within arm's reach without moving the base.
Key: A second, lower grasp, re-centred and re-aligned from the wrist picture, held the sponge through the lift. It was released inside the cabinet with a level hand, and success came only while the hand was backing out, 26 steps after the gripper had opened.
1. Go above the sponge with the hand pointing down, then descend almost to the counter.
   before: Hand empty above the sponge after a failed grasp, base within reach. x, y: centre of the sponge's green pixels in the wrist picture, projected at z=0.935 (about mid-sponge); long_yaw: world direction of its long axis from the same pixels (34°); 1.03: about 10 cm above the counter; 0.922: 4 mm below the counter surface.
   code:
       x, y, _ = p_center
       m1 = robot.goto((x, y, 1.03), pitch=90, yaw=long_yaw, grip=0.95)
       m2 = robot.goto((x, y, 0.922), pitch=90, yaw=long_yaw)
   after: Hand at z 0.929, yaw 34°, open around the sponge. (step 103)
   why: The first grasp, at the measured centre and grip_yaw 11°, stopped at z 0.935 and the sponge slipped out during the lift. Centre, yaw and depth were all changed, so the record does not show which one mattered.
2. Close the gripper and lift straight up.
   before: Open fingers around the sponge near the counter. 1.08: about 15 cm above the counter.
   code:
       g = robot.gripper('close')
           m3 = robot.goto((x, y, 1.08), pitch=90, yaw=long_yaw)
   after: Holding, grip about 6.2 cm wide; hand at z 1.073. (step 130)
3. Raise the sponge to a point in front of the open cabinet, hand level and facing in.
   before: Sponge held above the counter. approach = (0.35, -0.05, 1.52): 27 cm short of the release point in x, same y, about 10 cm above the shelf (z 1.415). chosen_pitch = 0 (level), the first pitch for which all three points were reachable; yaw 0 faces +x, into the cabinet.
   code:
       target_y = -0.05
       approach = (0.35, target_y, 1.52)
           print("1. Approach:", robot.goto(approach, pitch=chosen_pitch, yaw=0, roll=0))
   after: Hand at (0.352, -0.050, 1.511), level. (step 177)
4. Move straight in, then lower towards the shelf.
   before: Level hand in front of the opening with the sponge. x 0.62: about 17 cm short of the shelf's measured back corner (x 0.792); z 1.52, then 1.47: about 10 cm, then 5.5 cm above the shelf.
   code:
       inside_hi = (0.62, target_y, 1.52)
       inside_lo = (0.62, target_y, 1.47)
           print("2. Inside hi:", robot.goto(inside_hi, pitch=chosen_pitch, yaw=0, roll=0))
           print("3. Inside lo:", robot.goto(inside_lo, pitch=chosen_pitch, yaw=0, roll=0))
   after: Hand stopped at (0.612, -0.057, 1.488), 21 mm short of the target, about 7 cm above the shelf. This was good enough to release. (step 218)
5. Open the gripper and back straight out to the approach point.
   before: Hand inside the cabinet above the shelf; approach: the same point in front of the cabinet as before.
   code:
           print("4. Open:", robot.gripper('open'))
           print("5. Back out:", robot.goto(approach, pitch=chosen_pitch, yaw=0, roll=0))
   after: Gripper fully open at step 231 with no success yet; the episode ended in success during the move back. (step 257)
