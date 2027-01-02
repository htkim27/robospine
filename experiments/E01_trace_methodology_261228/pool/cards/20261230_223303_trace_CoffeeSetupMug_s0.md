### CoffeeSetupMug (201 steps)
Scene: An upright mug, open at the top, stood on the counter just in front of the coffee machine, about 12 cm from the drip tray centre. The tray surface was about 4-5 cm above the counter, and the way back from the machine towards the robot was free.
Key: The mug was held by its near-left rim wall, moved with the same hand-to-mug offset onto the drip tray and released there. Success did not come at release: it came 40 steps later, 2 steps into the homing move, with the open hand already about 18 cm back and 13 cm up from the release point.
1. Back the base away from the counter.
   before: Base at (0, 0), arm at home, mug centre only about 0.19 m ahead in x. -0.32: distance back; -0.05: sideways shift, between mug y (-0.023) and tray y (-0.114); 0: heading kept.
   code:
       print(robot.drive(-0.32, -0.05, 0))
   after: Base at (-0.328, -0.051), mug about 0.52 m ahead; dry runs of the pick and place poses were all reachable. (step 27)
2. Move the open hand above the left rim wall of the mug.
   before: Hand at home. Rim centre (0.194, -0.023, 1.014) and left rim edge y 0.014 came from pixels in two views. x: rim centre + 5 mm; y: left rim edge; z: rim + 6 cm; grip 0.5: half open.
   code:
       mv = robot.goto((0.199, 0.014, 1.074), pitch=60, yaw=0, roll=0, grip=0.5)
   after: Hand at (0.192, 0.013, 1.075), pitch 60; the wrist picture was used to check the pinch point. (step 61)
3. Go down slowly over the wall and close.
   before: Open hand 6 cm above the left rim. x, y: as above; z: 1.4 cm below the rim.
   code:
       mv = robot.goto((0.199, 0.014, 1.000), pitch=60, yaw=0, roll=0, speed=0.1)
       if mv.ok:
           g = robot.gripper('close')
   after: Holding, closed on about 0.8 cm (the wall). (step 89)
4. Lift the mug straight up, then carry it level over the drip tray.
   before: Mug held at the left rim, still on the counter. First goto: grasp x, y, z + 7 cm. Second: x is tray centre (0.269) + 1.1 cm; y is tray centre (-0.114) + about 4 cm, since the hand holds the mug 3.7 cm left of its centre; same z.
   code:
           if g.holding:
               mv2 = robot.goto((0.199, 0.014, 1.070), speed=0.1)
               if mv2.ok:
                   mv3 = robot.goto((0.280, -0.073, 1.070), speed=0.1)
   after: Hand at (0.275, -0.068, 1.069), still holding, mug above the tray. (step 138)
5. Lower the mug slowly onto the tray and open the gripper partly.
   before: Mug held above the tray. x, y: same place target; z: grasp height + 4.5 cm, about the tray's height above the counter; 0.4: partial opening.
   code:
       print(robot.goto((0.280, -0.073, 1.045), speed=0.05))
       print(robot.gripper(0.4))
   after: Hand at (0.280, -0.072, 1.046), gripper open with a gap of about 2.8 cm; episode not yet over. (step 161)
6. Draw the hand off the rim, back away and go home.
   before: Mug released, fingers still around its wall. First by: 7 cm back along the 60° hand direction (3.5 cm back, 6 cm up); second: 15 cm back towards the robot and 8 cm up.
   code:
       print(robot.goto(by=(-0.035, 0, 0.0606), speed=0.1))
       print(robot.goto(by=(-0.15, 0, 0.08)))
       print(robot.home())
   after: Hand at (0.101, -0.073, 1.177) at step 199; success was reported 2 steps into the homing move. (step 201)
