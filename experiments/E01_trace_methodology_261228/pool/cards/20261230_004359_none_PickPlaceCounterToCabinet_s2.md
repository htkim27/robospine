### PickPlaceCounterToCabinet (482 steps)
Scene: An upright spray bottle about 25.5 cm tall stood on the counter (surface z 0.925), with a toaster close by on its right. The already open cabinet above had an opening only about 27 cm high: shelf top z 1.407, front edge x 0.403, upper lip about z 1.675.
Key: The bottle was carried upright and slid in slowly at a corrected hand height (z 1.494), leaving roughly a centimetre or less above and below; entries at z 1.566 and 1.484 were blocked. The episode ended after release, while the open hand was backing out of the cabinet.
1. Back the base away from the counter, in line with the bottle.
   before: Hand empty, bottle at (0.377, -0.195). Target x -0.25: about 63 cm short of the bottle; y -0.2: the bottle's y; heading 0: facing the counter.
   code:
       print(robot.drive(to=(-0.25,-0.2),heading=0))
   after: Base at (-0.256, -0.205), heading 0. (step 27)
   why: From the starting base position, dry runs could not reach low hand poses in front of the bottle (x 0.23, z 0.99 to 1.05).
2. Open the hand in front of and above the bottle, then move slowly down and forward around its body.
   before: Base 63 cm from the bottle. First pose: 12 cm before the bottle, 14 cm above the counter. Second: x 1 cm past the measured centre, y the bottle's, z 8 cm above the counter. p was 30, the pitch that was reachable.
   code:
       print(robot.goto((0.26,-0.2,1.065),pitch=30,yaw=0,roll=0,grip='open'))
       m=robot.goto((.388,-.197,1.005),pitch=p,yaw=0,roll=0,speed=.12);print(m);break
   after: Grasp point at (0.384, -0.198, 1.004), pitch 30, bottle between the fingers. (step 94)
   why: From this base position, pitches 0 to 20 were not reachable at grasp height; 30 was.
3. Close the gripper and lift 5 cm.
   before: Open hand around the bottle, 8 cm above its base.
   code:
       g=robot.gripper('close');print(g)
       print(robot.goto(by=(0,0,.05)))
   after: Holding at 7.3 cm width, hand at z 1.050; the bottle rose with it. (step 113)
4. Pull the bottle back, raise it in front of the cabinet, then drive the base forward.
   before: Bottle held just above the counter. First pose: 19 cm back and 5 cm up. Second: x 22 cm before the shelf edge, z 16 cm above the shelf. Drive 0.22: brings the cabinet interior within reach.
   code:
       for q in [(.2,-.18,1.10),(.18,-.15,1.57)]:
       m=robot.goto(q,pitch=30,yaw=0,roll=0);print(m)
       print(robot.drive(forward=0.22))
   after: The drive was blocked 6 cm early with the hand at this height, which was too high for the opening. The base stayed at (-0.100, -0.204), from which the insertion later worked. (step 204)
   why: Before the drive, poses inside the cabinet (x 0.45 to 0.55) were not reachable.
5. In front of the opening, set the exact hand height and pitch.
   before: Base at x -0.100, bottle held upright before the shelf edge. z 1.493: shelf top 1.407 + 8 cm from bottle base to grasp + under 1 cm clearance. y -0.13: the chosen lane. 32.5: pitch 30 plus a correction for a slight lean. servo (defined in the record) repeats a slow goto, adding the remaining z and pitch error, until within 3 mm and 0.8 deg.
   code:
       ok=servo(.31,1.493);print(ok,robot.state())
       ok=servo(.33,1.4935,32.5);print(ok)
   after: Hand at (0.329, -0.130, 1.493), pitch 32, no contact. (step 326)
   why: An entry with the hand at z 1.484 was blocked at the front of the cabinet; measuring then put the shelf top at 1.407, not 1.40.
6. Slide the bottle straight in, in short slow moves at constant height.
   before: Bottle at the opening at the corrected height. The x values run from 4 cm before the shelf edge to 12.5 cm behind it.
   code:
       for x in(.365,.40,.44,.49,.53):
       m=robot.goto((x,-.13,1.494),pitch=32.5,yaw=0,roll=0,speed=.07);print(m)
       if not m.ok or m.blocked: break
   after: Hand at (0.528, -0.130, 1.496), no contact, bottle inside the cabinet. (step 414)
7. Lower slightly, open the gripper and back out.
   before: Bottle upright, 12.5 cm behind the shelf edge. z 1.487: about 1 cm down onto the shelf. The first retreat is 3 cm back along the 32.5 deg hand axis (c, s_: its cosine and sine), then 9 cm back and 2 cm up, then to 15 cm before the shelf edge.
   code:
       print(robot.goto((.528,-.13,1.487),speed=.05))
       print(robot.gripper('open'))
       print(robot.goto(by=(-.03*c,0,.03*s_),speed=.08))
       print(robot.goto(by=(-.09,0,.02),speed=.12))
       print(robot.goto((.25,-.13,1.53)))
   after: The hand stopped at z 1.494 and released; it was at x 0.417 at step 468, and success came during the last retreat. (step 482)
