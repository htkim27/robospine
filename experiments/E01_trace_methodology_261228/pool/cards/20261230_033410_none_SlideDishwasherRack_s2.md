### SlideDishwasherRack (239 steps)
Scene: The dishwasher is under the counter, to the robot's right, with its door half open and leaning toward the robot (top edge about x 0.035, z 0.66). The top rack stands partly out behind it, front rim about x 0.2, z 0.60-0.65, y -0.21 to -0.64, leaving a gap of about 16 cm between door edge and rim.
Key: Closed fingers were lowered into the gap between the door's top edge and the rack front, at rim height and mid-width. The base then drove straight forward with the arm pose held; the episode ended during such a drive, with the hand last read at x 0.429, about 0.31 m beyond where it was lowered.
1. Back away from the counter, move sideways to the rack's centre line, then back off further, facing the dishwasher.
   before: Base at (0, 0), heading 0, arm in home pose. y -0.42: middle of the rack's width. x -0.61: about 0.73 m behind the point in the gap where the fingers go down (x 0.115).
   code:
       print(robot.drive(to=(-0.45,-0.0)))
       print(robot.drive(to=(-0.42,-0.42),heading=0))
       print(robot.drive(to=(-0.61,-0.42),heading=0))
   after: Base at (-0.617, -0.420), heading 0, centred on the rack. (step 85)
   why: From base x -0.42, dry runs into the gap at rim height with pitch 50 were not reachable. A scan showed pitch 50 works at that height with the hand 0.66-0.78 m ahead of the base.
2. Close the gripper and bring the hand above the gap, pitched 50.
   before: Base centred on the rack, arm in home pose. x .11: between door edge (0.035) and rack rim (about 0.2); y -.42: rack centre; z .85: about 19 cm above the door edge.
   code:
       print(robot.goto((.11,-.42,.85),pitch=50,yaw=0,roll=0,grip='close'))
   after: Hand at (0.102, -0.422, 0.851), pitch 50, above door and rack. (step 143)
3. Lower the closed fingers slowly into the gap.
   before: Hand above the gap, base still. x .115: in the gap, about 8 cm past the door edge; z .635: rack rim height, just below the door edge.
   code:
       m=robot.goto((.115,-.42,.635),speed=.12);print(m)
   after: Hand at (0.114, -0.420, 0.637), pitch 50, between door and rack front. (step 185)
4. Push the rack in by driving the base forward, arm pose unchanged.
   before: Fingers in the gap in front of the rack, base at x -0.617. f: forward distances in metres, 0.26 in total; the rim is about 9 cm ahead of the hand.
   code:
       for f in (.12,.08,.06):
         d=robot.drive(forward=f);print(d,robot.state().at)
         if not d.reached: break
   after: Base at x -0.343, hand at (0.389, -0.420, 0.635). All three drives completed; the rack had moved in but the episode was not over. (step 225)
   why: The dry runs showed the arm cannot hold low pitches close in, so the base made the push.
5. Keep driving forward in 4 cm pushes until the episode ends.
   before: Hand still behind the rack front at x 0.389, base at x -0.343. f: 4 cm per push, up to three.
   code:
       for f in (.04,.04,.04):
         d=robot.drive(forward=f);print(d,robot.state().at)
         if not d.reached: break
   after: First push brought the hand to x 0.429 and the base to x -0.302; SUCCESS came during the second. (step 239)
   why: The first 0.26 m of driving had not completed the task.
