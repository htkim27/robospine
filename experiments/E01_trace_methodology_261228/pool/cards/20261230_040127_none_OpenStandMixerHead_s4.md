### OpenStandMixerHead (203 steps)
Scene: A stand mixer on the counter in front of the robot, side-on: its head runs along y, free end at the left (+y, y about 0.16), hinge taken to be at the right. Head top z about 1.23, front lower edge near the free end about z 1.155, bowl below.
Key: Closed fingers were put under the front lower edge of the head near its free end, then pushed up along an arc about an x axis at the estimated hinge. The episode ended in success during this push_arc; how far the head had turned was not measured.
1. Back the base away from the counter.
   before: Base at (0, 0) heading 0, hand at home, gripper half open. -0.12: 12 cm straight back, to give the arm room.
   code:
       print(robot.drive(-0.12,0,0))
   after: Base at (-0.125, 0.000), heading 0. (step 16)
   why: Dry runs from the start position found the level (pitch 0) hand mostly unable to reach under the head; 10 cm further back, pitches of 20-50° were reachable.
2. Close the gripper and bring the hand in front of the head's free end, pitched 35° down.
   before: Base backed up. y 0.14: about 2 cm inside the free end (y about 0.16). First point: about 12 cm in front of the head's front lower edge (x about 0.27) and 11 cm above it; second: about 6.5 cm in front, 5 cm above.
   code:
       print(robot.goto((0.15,0.14,1.27),pitch=35,yaw=0,roll=0,grip='close'))
       print(robot.goto((0.205,0.14,1.205),pitch=35))
   after: Closed hand at (0.201, 0.139, 1.205), pitch 35, in front of the head. (step 47)
3. Lower the fingertips to the edge's height, then slide them slowly in under it.
   before: Hand in front of the head. Edge at y 0.14 estimated at x 0.271, z 1.155. First point: 4.5 cm in front of the edge, at its height; second: at the edge's x, about 2.7 cm below it.
   code:
       print(robot.goto((0.225,0.14,1.15),pitch=35))
       m=robot.goto((0.272,0.14,1.128),pitch=30,speed=0.12);print(m)
   after: Hand at (0.270, 0.141, 1.137), pitch 30, about 2 cm below the estimated edge. (step 72)
4. Push the free end up along an arc around the hinge.
   before: Closed fingertips under the edge at y 0.14. (0.27, -0.05, 1.16): estimated hinge point, x of the fingers, y 19 cm to the right of them, z about the head's lower edge; axis x, across the head; 80: degrees, positive lifts the +y end.
   code:
       print(robot.push_arc((0.27,-0.05,1.16),80,axis='x'))
   after: The episode ended in success during the push; final hand pose and head angle not recorded. (step 203)
