### TurnOffStove (662 steps)
Scene: Stove with a row of knobs on its front panel, facing the robot. The rear right burner's knob was measured at (0.161, -0.178, 0.815), low enough that the hand reached it only pitched down about 40°, with the base well back.
Key: Gripping the knob and rolling the hand in the positive direction, from roll -20 toward +35, then releasing, returning to -20 and repeating. The episode ended during the second positive turn, with the knob held.
1. Drive the base back to 0.65 m from the knob.
   before: Arm at home, base at about (-0.07, -0.16), heading about 0, only 0.23 m short of the knob in x. x, y, z: the knob, triangulated from the left and right pictures; bx: current base x; 0.65: base-to-knob distance in x.
   code:
       x, y, z = knob.xyz
       bx, by = robot.state().base
       print("drive:", robot.drive((x - 0.65) - bx, 0, 0))
   after: Base at (-0.497, -0.157), about 2 cm from the knob in y. (step 462)
   why: With the base 0.23 m from the knob, every pitch tried from 0 to 70 was unreachable; dry runs at pitch 40 passed at 0.65 and 0.70 m, not at 0.35 to 0.55 m.
2. Move the open hand in front of and above the knob, already rolled to -20.
   before: Arm at home, base 0.65 m back. pre: 4.6 cm toward the robot from the knob and 3.9 cm above it, about 6 cm back along the 40° approach line.
   code:
       pre = (x - 0.046, y, z + 0.039)
       print("pre:", robot.goto(pre, pitch=40, yaw=0, roll=-20, grip='open'))
   after: Hand at (0.110, -0.177, 0.857), pitch 41, roll -20, open. (step 514)
   why: Two earlier grips at roll 0 blocked: the turn toward -45 stopped at roll -6, the turn toward +45 at roll 8.
3. Go in along the pitch line and close on the knob.
   before: Open hand at pre, roll -20. x - 0.01: 1 cm short of the measured knob point.
   code:
       m1 = robot.goto((x - 0.01, y, z), pitch=40, yaw=0, roll=-20)
       g = robot.gripper('close')
   after: Hand at (0.149, -0.179, 0.818), holding something about 4.0 cm wide. (step 534)
4. Turn the held knob by rolling the hand to +35.
   before: Knob held at roll -20, pitch 40. 35: target hand roll, a 55° turn in the positive direction.
   code:
       m2 = robot.goto(roll=35)
   after: Hand reached roll 33 without blocking; the episode was not over yet. (step 577)
5. Release, back out to pre at roll -20, and grip the knob again.
   before: Hand on the knob at roll 33. pre and x - 0.01 as before; the last two lines are the start of the loop's second pass.
   code:
       robot.gripper('open')
       robot.goto(pre, pitch=40, yaw=0, roll=-20)
       m1 = robot.goto((x - 0.01, y, z), pitch=40, yaw=0, roll=-20)
       g = robot.gripper('close')
   after: Hand at (0.149, -0.177, 0.818), roll -20, holding about 4.0 cm again. (step 636)
   why: The first turn did not end the episode.
6. Turn again toward roll +35.
   before: Knob held again at roll -20, pitch 40.
   code:
       m2 = robot.goto(roll=35)
   after: Success came 26 steps into this turn; the roll reached is not recorded. (step 662)
