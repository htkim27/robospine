### PickPlaceDrawerToCounter (239 steps)
Scene: The drawer was already open, with the measuring cup in it (centre z 0.738, underside 0.705), below and partly under the counter edge (counter top z 0.922). The cup's handle pointed towards the robot, and the counter had a free spot within reach without moving the base.
Key: The cup was gripped by its handle, about 13 cm nearer the robot than the measured cup centre, drawn towards the robot before lifting, and released on the counter. Success did not come at release or after the 11 cm lift, but 10 steps into the arm's move home, with the hand empty and moving away.
1. Hold the open hand over the near part of the drawer to see the handle with the wrist camera.
   before: Base at (0, 0), never moved. Gripper already opened by the previous move, hand at (0.383, -0.255, 0.986) above the cup centre. 0.28: about 10 cm nearer the robot than the measured cup centre (x 0.384); -0.258: the cup centre's y; 0.92: counter-top height.
   code:
       m = robot.goto((0.28, -0.258, 0.92), pitch=90, yaw=0)
   after: Hand at (0.283, -0.256, 0.922), pointing down; the handle was picked out in the wrist picture. (step 55)
   why: From above the cup centre, measuring the cup again gave no depth readings.
2. Locate the handle from its wrist pixel, go above it, descend and close.
   before: Hand open above the drawer. (295, 360): the handle's pixel in the wrist picture; z=0.765: estimated handle height, just under the measured cup top (0.771); 0.85: about 8 cm above the handle; 0.755: 1 cm below its estimated height.
   code:
       h = robot.to_world('wrist', (295, 360), z=0.765)
       hx, hy, hz = h.xyz
       m1 = robot.goto((hx, hy, 0.85), pitch=90, yaw=0)
       m2 = robot.goto((hx, hy, 0.755), pitch=90, yaw=0)
       g = robot.gripper('close')
   after: Handle at (0.255, -0.286). The descent stopped 28 mm short at (0.241, -0.263, 0.761), yet the gripper closed on something about 3.2 cm wide and reported holding. (step 95)
3. Pull the cup towards the robot, then lift it above counter height.
   before: Hand holding the handle in the drawer at z 0.761. -0.12: 12 cm towards the robot, to clear the counter edge; 0.02: slight rise; hx, hy: the handle point; 1.05: about 13 cm above the counter top.
   code:
       m3 = robot.goto(by=(-0.12, 0, 0.02))
       m4 = robot.goto((hx - 0.12, hy, 1.05), pitch=90, yaw=0)
   after: The pull stopped 29 mm short near a joint limit, at (0.145, -0.248, 0.774); the lift still reached (0.135, -0.285, 1.041) with the cup held. (step 147)
4. Carry the cup over the free counter spot, lower it and open.
   before: Cup held by the handle in front of the counter, above its top. 0.50, -0.05: a free counter spot; 1.08: about 16 cm above the counter top; 0.99: about 7 cm above it, as the cup hangs below the hand.
   code:
       m1 = robot.goto((0.50, -0.05, 1.08), pitch=90, yaw=0)
       m2 = robot.goto((0.50, -0.05, 0.99), pitch=90, yaw=0)
       g = robot.gripper('open')
   after: Hand at (0.499, -0.050, 0.995), gripper fully open; the episode had not ended yet. (step 214)
5. Lift the empty hand straight up and send the arm home.
   before: Open hand at the release point, cup released. 0.12: 12 cm straight up.
   code:
       m3 = robot.goto(by=(0, 0, 0.12))
       h = robot.home()
   after: The lift reached z 1.104 at step 229 without ending the episode; success came during the move home. (step 239)
