### SlideDishwasherRack (344 steps)
Scene: The dishwasher is under the counter to the robot's right, its door part-way down (free edge at about x 0.0, z 0.64; left edge at y -0.12). The top rack's front rail runs along y at about x 0.31, z 0.645, just below the control panel and within reach above the door.
Key: The gripper closed on the rack's front rail (about 1.5 cm wide, holding) and pulled it straight toward the robot at constant height; the episode ended in success during this pull. The door was not lowered first: pushing it moved it only 2° and cost 120 steps.
1. Back the base away, then park it to the left of the open door.
   before: Base at (0, 0), arm at home. -0.45: straight back. (-0.15, 0.18): x behind the door's free edge (x 0.0), y about 30 cm left of the door's left edge (y -0.12); heading still faces the counter.
   code:
       print(robot.drive(-0.45,0,0))
       print(robot.drive(to=(-0.15,0.18),heading=0))
   after: Base at (-0.143, 0.184), heading 0; dry runs show the rail and the pull path to be reachable. (step 61)
2. Bring the half-open hand in front of and above the rail, tilted 45° down and rolled 90°.
   before: Hand above the door at (0.054, -0.351, 0.567) after the useless door push; base unchanged. x, z: about 6 cm nearer the robot and 6 cm higher than the rail, so the hand can go in along its 45° pitch; y -0.36: a point along the rail. Roll 90 puts one finger above and behind the rail, the other below and in front.
   code:
       m=robot.goto((.25,-.36,.71),pitch=45,yaw=0,roll=90,grip=0.55);print(m)
   after: Hand at (0.249, -0.357, 0.708), pitch 46, roll 88, lined up with the rail. (step 307)
3. Move diagonally in so that the rail sits between the fingers.
   before: Hand at the pre-grasp point, half open. x, z: the measured rail (about 0.31, 0.645); same y, pitch and roll.
   code:
       m=robot.goto((.314,-.36,.645),pitch=45,yaw=0,roll=90);print(m)
   after: Hand at (0.310, -0.360, 0.648). (step 320)
4. Close the gripper on the rail.
   before: Rail between the open fingers.
   code:
       g=robot.gripper('close');print(g)
   after: Closed on something about 1.5 cm wide, holding. (step 327)
5. Pull the rack slowly straight toward the robot.
   before: Rail held at x 0.31, rack almost fully in. x 0.08: about 23 cm toward the robot; y and z stay at the grasp values.
   code:
       if g.holding or g.width_m>0.002:
         print(robot.goto((.08,-.36,.65),speed=.2)); print(robot.state())
   after: Success reported during the pull; the final hand and rack positions were not recorded. (step 344)
