### CoffeeSetupMug (274 steps)
Scene: A green mug (about 9.5 cm tall) stood on the counter in front of and to one side of the coffee machine, about 13 cm from the point under the spout. The portafilter handle sticks out above the drip tray, in the way of the hand; the spout was about 16 cm above the tray.
Key: The mug was brought under the spout with a flatter, more sideways hand (pitch 25, yaw -50) after pitch 40, yaw -40 stopped 61 mm short, then lowered and released. Success came neither at release nor during the 12 cm retreat, but 16 steps into the arm's move home, with the mug already standing free.
1. Drive the base back and to the side, turned towards the machine.
   before: Base at (0, 0) heading 0, arm at home, gripper empty. Mug at (0.310, -0.096), spout at (0.440, -0.099): the new base is about 0.6 m from the mug in x and 0.25 m to its +y side, heading -20 towards it.
   code:
       print(robot.drive(to=(-0.25, 0.15), heading=-20))
   after: Base at (-0.257, 0.150) heading -20; dry runs for pre-grasp, grasp and place were reachable at many yaw/pitch pairs. (step 25)
   why: From the starting base, dry runs found no yaw/pitch that reached pre-grasp, grasp and place (with a slightly different place point and angles).
2. Approach the mug along the hand's yaw with the gripper open, then move slowly onto it.
   before: Hand at home, mug on the counter. mug_c: measured mug centre x, y; y, p: hand yaw -40, pitch 40; u: unit vector along the yaw; pre: 11 cm back from the mug, raised to follow the pitch; 0.980: 1 cm above the mug's centre height.
   code:
       pre = (*(mug_c - 0.11 * u), 0.980 + 0.11 * math.tan(math.radians(p)))
       m1 = robot.goto(pre, pitch=p, yaw=y, roll=0, grip='open')
           m2 = robot.goto((*mug_c, 0.980), pitch=p, yaw=y, roll=0, speed=0.12)
   after: Hand at (0.316, -0.085, 0.991), 17 mm short of the target, with the mug between the fingers. (step 93)
3. Close the gripper and lift the mug straight up.
   before: Open fingers around the mug on the counter. 0.075: lift of 7.5 cm, putting the mug's base above the drip tray, which is about 6 cm above the counter.
   code:
       g = robot.gripper('close')
           m = robot.goto(by=(0, 0, 0.075), speed=0.12)
   after: Holding, fingers about 6.7 cm apart; hand at (0.316, -0.084, 1.062). (step 122)
4. Back the held mug away from the machine and turn the hand flatter and more sideways.
   before: Mug held, hand stopped at (0.383, -0.091, 1.040) after the failed straight move. (0.34, -0.05): about 11 cm from the spout point, back along the new yaw; 1.05: carrying height.
   code:
       m1 = robot.goto((0.34, -0.05, 1.05), pitch=25, yaw=-50, roll=0, speed=0.12)
   after: Hand at (0.341, -0.053, 1.047), pitch 25, yaw -49, mug still held. (step 174)
   why: Going straight in at pitch 40, yaw -40 stopped 61 mm short; the wrist picture was read as the hand hitting the portafilter handle. Of pitch 15, 20 and 25, only 25 was reachable.
5. Move the mug in under the spout along the new yaw, then lower it slowly onto the tray.
   before: Mug held at the back-off point. 0.440, -0.105: measured spout x, y (within 1 cm); 1.048: tray height (about 0.98) plus the grip's height above the mug's base (about 7 cm); -0.015: final lowering.
   code:
           m2 = robot.goto((0.440, -0.105, 1.048), pitch=25, yaw=-50, roll=0, speed=0.10)
               m3 = robot.goto(by=(0, 0, -0.015), speed=0.05)
   after: Hand at (0.431, -0.100, 1.038), 1 cm lower; the finger gap had changed from 6.7 to 6.3 cm on the way in, so the mug shifted slightly. (step 218)
6. Release the mug, back out along the hand's yaw while rising, then send the arm home.
   before: Mug under the spout, still in the fingers. u: unit vector along the hand's yaw (-50); 0.12: 12 cm straight back; 0.04: 4 cm up.
   code:
       print(robot.gripper('open'))
       y = -50
       u = np.array([math.cos(math.radians(y)), math.sin(math.radians(y))])
       print(robot.goto(by=(-0.12 * u[0], -0.12 * u[1], 0.04), speed=0.12))
       print(robot.home())
   after: Gripper open at step 231, hand 12 cm back at step 258, success reported during the move home. (step 274)
