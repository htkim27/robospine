### CloseBlenderLid (247 steps)
Scene: The black lid lay flat on the counter (z 0.922) with its knob up, about 0.4 m to the left (+y) of the upright blender (centre about (0.306, 0.079), top 1.212). From the start pose only one camera measured each object, and stereo gave no depth on the black lid.
Key: The lid was held by its knob, lined up over the blender by pictures, lowered until the hand was blocked, then released. Success did not come at contact, on opening or during the 12 cm lift, but 18 steps into robot.home(), with the empty hand moving away.
1. Drive the base sideways towards the lid.
   before: Base at (0, 0), heading 0, hand empty. 0.20: metres to the left, towards the lid's side.
   code:
       d = robot.drive(0, 0.20, 0)
   after: Base at (0.000, 0.207); lid and blender both in reach with no further driving. (step 20)
   why: From the start pose the right camera did not show the lid properly.
2. Move the open hand above the knob, pointing down.
   before: Lid on the counter. knob: rough knob point (0.316, 0.471, 0.954), from the same point picked in the left and wrist pictures; +0.10: 10 cm above it.
   code:
       target_above = (knob.xyz[0], knob.xyz[1], knob.xyz[2] + 0.10)
           m = robot.goto(target_above, pitch=90, yaw=0, grip='open')
   after: Hand at (0.315, 0.467, 1.060), with the knob in the wrist picture. (step 55)
   why: Measuring the lid failed for lack of depth, and the two-view knob point was uncertain (rays 25 mm apart).
3. Locate the knob again from the wrist picture, then descend and grip it.
   before: Hand above the lid. (225, 330): knob centre in the wrist picture; z=0.940: assumed knob height, about 2 cm above the counter; 1.02: approach height; 0.935: grip height, about 1 cm above the counter.
   code:
       knob_xy = robot.to_world('wrist', (225, 330), z=0.940)
       m1 = robot.goto((knob_xy.xyz[0], knob_xy.xyz[1], 1.02), pitch=90, yaw=0, grip='open')
       m2 = robot.goto((knob_xy.xyz[0], knob_xy.xyz[1], 0.935), pitch=90, yaw=0)
       g = robot.gripper('close')
   after: Hand at (0.317, 0.486, 0.944), holding something about 4.9 cm wide. The new knob point was 1.5 cm further in y than the first. (step 87)
4. Lift the lid above the blender's top and carry it over.
   before: Knob gripped at the counter. 1.32: about 11 cm above the blender top (1.212); (0.29, 0.06): near the measured blender centre.
   code:
           m3 = robot.goto((knob_xy.xyz[0], knob_xy.xyz[1], 1.32), pitch=90, yaw=0)
       m = robot.goto((0.29, 0.06, 1.32), pitch=90, yaw=0)
   after: Hand at (0.290, 0.067, 1.319) above the blender, but the lid not yet lined up. (step 163)
5. Correct the position by the pictures, then lower the lid to the rim.
   before: Lid held above the blender. (0.315, 0.022): hand position corrected by eye from the pictures, 2.5 cm in +x and about 4 cm in -y from the last target; 1.245: about 3 cm above the blender top.
   code:
       m1 = robot.goto((0.315, 0.022, 1.32), pitch=90, yaw=0)
       m2 = robot.goto((0.315, 0.022, 1.245), pitch=90, yaw=0)
   after: Hand at (0.316, 0.022, 1.253). (step 184)
   why: The blender centre came from one-sided views, and going there left the lid visibly out of line.
6. Press down slowly, open the gripper, rise and go home.
   before: Hand at z 1.253 with the lid at the rim. 1.225: 2 cm below the last target, to press; (0.320, 0.027): 5 mm shift in x and y; 0.12: metres straight up.
   code:
       m1 = robot.goto((0.320, 0.027, 1.225), pitch=90, yaw=0, speed=0.05)
       g = robot.gripper('open')
       m2 = robot.goto(by=(0, 0, 0.12))
       h = robot.home()
   after: The press was BLOCKED at (0.316, 0.022, 1.252), so the hand did not move: the lid was already bearing on the blender. Gripper open at step 214, hand at z 1.368 at step 229, success during home. (step 247)
