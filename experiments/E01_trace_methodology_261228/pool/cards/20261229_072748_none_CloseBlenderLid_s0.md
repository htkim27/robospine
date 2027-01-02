### CloseBlenderLid (253 steps)
Scene: The blender stood on the counter (centre 0.285, 0.131, measured top 1.288) with its lid lying separately about 0.42 m to its left (centre 0.299, 0.547, top 0.963, about 4 cm high). The lid was too wide to grasp by the rim but had a graspable centre knob.
Key: The lid was held by its knob, lowered over the pitcher until the hand was blocked, and released there. Success did not come at the release or after the 5 cm rise, but 22 steps into robot.home(), while the empty hand was moving away.
1. Drive the base sideways to stand between lid and blender.
   before: Base at (0, 0), heading 0, gripper open and empty. 0.35: sideways (y) shift to a point between the blender (y 0.13) and the lid (y 0.55).
   code:
       d = robot.drive(0, 0.35, 0)
   after: Base at (0, 0.356); lid and blender positions both reachable without driving again. (step 28)
   why: From the start pose the lid had no depth readings and could not be measured.
2. Go above the lid and locate its knob in the wrist picture.
   before: Hand at home, open. cx, cy: measured lid centre; 1.10: about 14 cm above the lid top. (202, 282): the knob's pixel in the wrist picture taken from there; z=0.963: measured lid top.
   code:
       cx, cy = 0.299, 0.547
       m = robot.goto((cx, cy, 1.10), pitch=90, yaw=0, grip='open')
       knob = robot.to_world('wrist', (202, 282), z=0.963)
       kx, ky, kz = knob.xyz
   after: Hand open above the lid; knob put at (0.330, 0.580), 3 cm further in both x and y than the measured lid centre. (step 57)
   why: The measured lid centre did not match the knob seen in the wrist picture.
3. Descend onto the knob from above and close.
   before: Hand above the lid, pointing down. kx, ky: knob position; 1.05: about 9 cm above the lid top; 0.948: 1.5 cm below the lid top.
   code:
       m1 = robot.goto((kx, ky, 1.05), pitch=90, yaw=0, grip='open')
       m2 = robot.goto((kx, ky, 0.948), pitch=90, yaw=0)
       g = robot.gripper('close')
   after: The hand stopped at z 0.960, 1.2 cm short, but the grip closed on something about 6.1 cm wide and held. (step 97)
4. Lift the lid straight up, then carry it over the blender.
   before: Lid held by the knob. 1.40: about 11 cm above the measured blender top (1.288); (0.285, 0.131): measured blender centre.
   code:
       m3 = robot.goto((kx, ky, 1.40), pitch=90, yaw=0)
       m4 = robot.goto((0.285, 0.131, 1.40), pitch=90, yaw=0)
   after: Hand at (0.285, 0.137, 1.398) above the blender. (step 181)
5. Shift 3 cm forward and lower slowly until blocked.
   before: Lid held above the blender. 0.315: measured blender centre x + 3 cm, corrected from the pictures; 0.137: the hand's current y; 1.305: about 2 cm above the measured blender top.
   code:
       m1 = robot.goto((0.315, 0.137, 1.40), pitch=90, yaw=0)
       m2 = robot.goto((0.315, 0.137, 1.305), pitch=90, yaw=0, speed=0.08)
   after: Hand BLOCKED at (0.316, 0.139, 1.367), 6 cm above the target, pressing on something. (step 208)
   why: The blender was measured from one view with its far side hidden, and the pictures showed the lid off the pitcher rim.
6. Open the gripper, rise straight up and send the hand home.
   before: Hand blocked at z 1.367 with the lid. (0.315, 0.137): same x, y as the lowering; 1.42: about 5 cm above the release height.
   code:
       g = robot.gripper('open')
       m3 = robot.goto((0.315, 0.137, 1.42), pitch=90, yaw=0)
       h = robot.home()
   after: Fingers opened to 7.2 cm holding nothing (step 221), hand rose to 1.414 (step 231), and the episode ended in success during the move home. (step 253)
