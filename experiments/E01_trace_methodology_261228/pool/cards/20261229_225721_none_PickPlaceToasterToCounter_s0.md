### PickPlaceToasterToCounter (200 steps)
Scene: A toaster stood ahead and slightly right of the robot, with a slice of toast sticking out of its slot (top about z 1.156). A white plate lay on the counter (z 0.930) in front of it, and both were reachable without moving the base.
Key: The toast was located from two views after the hand had moved above it, gripped 2.5 cm below its top, lifted straight out and released low over the plate. The episode did not end at release or during the 15 cm rise, but 5 steps into the move home, so retreat well clear of the toast after letting go.
1. Move the hand above the toaster, pointing down, so the wrist camera sees the toast.
   before: Arm at home, base at (0, 0) heading 0. 0.52, -0.16: rough toast position from a poor two-view match; 1.28: about 12 cm above the toast top.
   code:
       m = robot.goto((0.52, -0.16, 1.28), pitch=90, yaw=0, grip=0.8)
   after: Hand at (0.517, -0.157, 1.283), gripper pointing down. (step 31)
   why: From home, measure('toast') gave no depth and the two-view rays passed 30-41 mm apart.
2. Locate the middle of the toast's top edge from the right and wrist pictures, then move above it.
   before: Hand above the toaster. (269, 223) and (261, 223): pixels of the same toast-top point in the right and wrist pictures; tz + 0.07: 7 cm above the toast top; grip 0.55: partly open.
   code:
       sp = robot.to_world('right', (269, 223), pair=('wrist', (261, 223)))
       tx, ty, tz = sp.xyz
       m1 = robot.goto((tx, ty, tz + 0.07), pitch=90, yaw=0, grip=0.55)
   after: Toast top at (0.587, -0.158, 1.156), rays only 3.3 mm apart; hand at (0.585, -0.159, 1.232). (step 44)
   why: The new point lay about 7 cm further forward in x than the rough one.
3. Descend straight onto the toast and close the gripper.
   before: Hand 7 cm above the toast top, pointing down, yaw 0. tz - 0.025: 2.5 cm below the toast top.
   code:
       m2 = robot.goto((tx, ty, tz - 0.025), pitch=90, yaw=0)
       g = robot.gripper('close')
   after: Hand at z 1.136, holding something about 2.1 cm wide. (step 65)
4. Lift the toast straight up out of the slot.
   before: Toast held, still in the toaster. tz + 0.12: 12 cm above the original toast top.
   code:
           m3 = robot.goto((tx, ty, tz + 0.12), pitch=90, yaw=0)
   after: Hand at (0.587, -0.158, 1.273), toast out of the toaster. (step 99)
5. Carry the toast over the plate at lift height, then lower it.
   before: Toast hanging from the hand. px, py: plate centre pixel in the right picture projected onto z 0.940; pz 0.940: estimated plate surface, 1 cm above the counter; 1.27: lift height; pz + 0.12: 12 cm above the plate, allowing for toast hanging about 10 cm below the grasp.
   code:
       px, py, pz = 0.253, -0.293, 0.940
       m1 = robot.goto((px, py, 1.27), pitch=90, yaw=0)
       m2 = robot.goto((px, py, pz + 0.12), pitch=90, yaw=0)
   after: Hand at (0.251, -0.290, 1.064) over the plate. (step 163)
   why: measure('white plate') covered only 25% of the outline and gave an off-centre point, so the centre pixel was used.
6. Open the gripper, rise straight up, then go home.
   before: Toast held low over the plate. 1.22: about 15 cm above the release height.
   code:
       g = robot.gripper('open')
       m3 = robot.goto((px, py, 1.22), pitch=90, yaw=0)
       h = robot.home()
   after: Open at step 177, hand at z 1.214 at step 195; success came 5 steps into the move home. (step 200)
   why: Release and the rise alone had not ended the episode.
