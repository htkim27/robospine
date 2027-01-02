### TurnOffStove (102 steps)
Scene: Stove knobs stand in a row along y at x about 0.25, z about 0.92, reachable from above. The leftmost (y 0.212), taken as the front left burner's, was the only one turned: its bar was about 77° from off.
Key: The gripper, pointing straight down, held the knob's bar (about 2.1 cm wide) and turned about its own axis over the fixed knob centre, with yaw falling from 77 towards 0. The episode ended during the move from yaw 28 to yaw 0, before that move reported back.
1. Move above the turned knob with the hand already lined up to its bar.
   before: Start of the episode, hand empty. x, y: about the measured knob centre (0.253, 0.212); z 1.06: about 14 cm above the measured knob point (0.923). pitch 90: gripper pointing down; yaw 77: the bar's estimated angle from off, so the fingers close across it; grip 0.6: partly open.
   code:
       print(robot.goto((0.253,0.208,1.06),pitch=90,yaw=77,roll=0,grip=0.6))
   after: Hand at (0.253, 0.203, 1.064), pitch 90, yaw 74. (step 32)
2. Descend slowly over the knob with the fingers open.
   before: Hand about 14 cm above the knob, empty. x, y: measured knob centre; z 0.935: about 1 cm above the measured knob point; yaw 77 as before; grip 0.5: slightly narrower opening.
   code:
       m=robot.goto((0.253,0.212,0.935),pitch=90,yaw=77,roll=0,grip=0.5,speed=0.12);print(m)
   after: Hand at (0.253, 0.211, 0.938), yaw 77. (step 59)
3. Close on the knob's bar.
   before: Open fingers on either side of the bar, hand at yaw 77.
   code:
       g=robot.gripper('close');print(g)
   after: Holding something about 2.1 cm wide. (step 64)
4. Turn the held knob towards off by lowering the yaw in stages at a fixed position.
   before: Knob held at yaw 77. x, y, z: the same grasp point throughout. y in the loop is the yaw: 50, 25, then 0 (the estimated off angle), then -8 (slightly past it).
   code:
       if g.holding:
           for y in (50,25,0,-8):
               print(robot.goto(m.at if y==99 else (0.253,0.212,0.935),pitch=90,yaw=y,roll=0))
   after: Yaw 53 at step 79 and 28 at step 95, position within a few mm; success came 7 steps into the move to yaw 0. The -8 move was never reached. (step 102)
