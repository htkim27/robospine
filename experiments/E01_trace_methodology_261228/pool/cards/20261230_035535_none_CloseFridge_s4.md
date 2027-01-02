### CloseFridge (623 steps)
Scene: A fridge with two French doors, both open about 90°: hinges near x 0.70, y ±0.42, free edges near x 0.31, door bottoms at z about 0.73. The base started centred in front at (0, 0), heading 0, with clear floor on the left; on the right, something unidentified stopped it at y -0.245.
Key: The closed hand was put on the outer side of each door, swept toward the middle, then pushed toward the fridge by driving the base forward. The episode ended during that forward drive on the right door, with the arm not commanded.
1. Back away from the open doors, then drive to the outer side of the left door.
   before: Base at (0, 0), heading 0, arm at home. -0.4: straight back, clear of the door edges at x 0.31. (-0.35, 0.6): about 0.65 short of the door edge in x, about 0.2 outside the left hinge line (y 0.42).
   code:
       print(robot.drive(-0.4,0,0))
       print(robot.drive(to=(-0.35,0.6),heading=0))
   after: Base at (-0.349, 0.609), heading 0; dry runs show the outer side of the door is reachable. (step 71)
2. Close the gripper and bring the hand round to just outside the left door, near its free edge.
   before: Base at (-0.349, 0.609). z 1.1: on the door, above its bottom (0.73). x 0.36: 5 cm in from the free edge (0.31). y 0.66, 0.62, then 0.50: outside the door plane (y 0.42), ending 8 cm from it. Yaw -65/-60: pointing toward the door.
   code:
       print(robot.goto((0.2,0.66,1.1),pitch=20,yaw=-65,grip='close'))
       print(robot.goto((0.36,0.62,1.1),pitch=20,yaw=-65))
       print(robot.goto((0.36,0.50,1.1),pitch=20,yaw=-60))
   after: Hand at (0.355, 0.501, 1.100), closed, outside the door. (step 237)
   why: A push started from y 0.62 travelled 12 cm, touched nothing and cost 96 steps, so the start was moved nearer the door.
3. Push the left door around its hinge with the arm.
   before: Hand 8 cm outside the door. (0.70, 0.42, 1.1): left hinge at hand height; 88: degrees to close; push (0, -1, 0): from the outside toward the middle.
   code:
       r=robot.push_arc((0.70,0.42,1.1),88,axis='z',push=(0,-1,0),press=0.04)
   after: Hand went 58 of 88° and stopped at (0.387, 0.268, 1.066) when the arm strained; door partly closed. (step 391)
4. Drive the base forward so the held-out hand pushes the left door the rest of the way.
   before: Base near (-0.35, 0.61), hand at (0.326, 0.302, 1.077) on the outer side of the part-closed door. (0.0, 0.42): 0.35 forward, y in line with the left hinge.
   code:
       print(robot.drive(to=(0.0,0.42),heading=0))
   after: Base stopped at (-0.092, 0.458) as the arm pressed at full force; hand at (0.522, 0.154, 1.083). The left door then looked shut. (step 459)
   why: The arm alone had strained at 58°, stretched too far.
5. Back out, then drive across to the right so the hand passes to the outer side of the right door.
   before: Base at (-0.092, 0.458), hand held out at (0.522, 0.154). -0.29: back until the hand is short of the open right door's edge (x 0.31). (-0.36, -0.5): mirror of the left-door base position.
   code:
       print(robot.drive(-0.29,0,0))
       print(robot.drive(to=(-0.36,-0.5),heading=0))
   after: Base blocked at (-0.367, -0.245), but the hand was at (0.246, -0.553, 1.085), already outside the right door (hinge y about -0.42). (step 528)
6. Drive forward so the hand goes past the free edge, along the outside of the right door.
   before: Base near (-0.36, -0.245), hand at (0.217, -0.512, 1.085), short of the door edge (x 0.31) and about 9 cm outside the door. 0.17: takes the hand about 8 cm past the edge.
   code:
       print(robot.drive(0.17,0,0))
   after: Base at (-0.190, -0.246), hand at (0.395, -0.510, 1.084). (step 583)
   why: The base could go no further right, and an arm move to y -0.62 was blocked, so the base did the moving.
7. Drive the base left so the hand sweeps the right door toward closed.
   before: Hand at (0.395, -0.510) outside the right door, arm held still. 0.28: leftward travel, carrying the hand across the hinge line (y -0.42) toward the middle; 0.03: slightly forward.
   code:
       print(robot.drive(0.03,0.28,0))
   after: Base at (-0.158, 0.042), hand at (0.425, -0.228, 1.089); right door judged over halfway shut. (step 608)
8. Drive forward to push the right door shut.
   before: Hand at (0.425, -0.228) on the outer side of the part-closed door, base at (-0.158, 0.042). 0.26: forward, toward the fridge front (hinges at x 0.70); 0.05: slightly left.
   code:
       print(robot.drive(0.26,0.05,0))
   after: The episode ended in success during this drive. (step 623)
