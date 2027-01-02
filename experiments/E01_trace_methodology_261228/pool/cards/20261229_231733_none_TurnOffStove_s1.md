### TurnOffStove (75 steps)
Scene: Electric cooktop directly ahead, with four knobs in a row along its front edge, turned from above. The leftmost, at (0.280, 0.300, 0.919), worked the front left burner; it was judged from the wrist picture to stand about 35° counter-clockwise of its off mark.
Key: The gripper pointed straight down, closed on the leftmost knob with its yaw matched to the knob's angle, then turned clockwise (yaw 35 towards -5). Success came during that turn, before the release and lift.
1. Move the open gripper above the leftmost knob, pointing straight down.
   before: Arm at home, base at (0, 0) heading 0, hand empty. Pixels: centre of the leftmost knob in the left and wrist pictures, paired to give its position; above: 8 cm over that point.
   code:
       spot = robot.to_world('left', (207, 370), pair=('wrist', (58, 321)))
       xyz = spot.xyz
       above = (xyz[0], xyz[1], xyz[2] + 0.08)
       m = robot.goto(above, pitch=90, yaw=0, roll=0, grip=0.6)
   after: Grasp point at (0.279, 0.296, 1.005), pitch 90, yaw 0. (step 39)
   why: Measuring the knob outlines directly failed for lack of depth readings, so the knob was located from two views.
2. Descend over the knob with the gripper turned to the knob's angle.
   before: Open gripper about 8 cm above the knob. x, y: the located knob; z: about 6 mm above its located height; yaw 35: the knob's counter-clockwise angle from off, estimated in the wrist picture.
   code:
       m1 = robot.goto((0.280, 0.300, 0.925), pitch=90, yaw=35, roll=0, grip=0.5)
   after: Grasp point at (0.280, 0.300, 0.934), yaw 32, gripper still open. (step 57)
3. Close the gripper on the knob.
   before: Open gripper at knob height, yaw 32.
   code:
       g = robot.gripper('close')
   after: Holding something about 3.8 cm wide. (step 62)
4. Turn the held knob clockwise by rotating the gripper's yaw.
   before: Knob held at yaw 32. yaw -5: 40° clockwise of the commanded 35, so 5° past the estimated off position.
   code:
           m2 = robot.goto(yaw=-5)
   after: Episode ended in success during this turn; the yaw reached was not reported. (step 75)
