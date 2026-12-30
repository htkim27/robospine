### PickPlaceCounterToCabinet (250 steps)
Scene: A banana (about 14 x 4 x 1 cm) lay flat on the counter at z 0.932, within arm's reach. The target was an open shelf above and behind it, its surface at about z 1.416 (measured under a shrimp lying on it at x 0.72, y -0.03).
Key: The banana was released over the open shelf from a tilted hand about 7 cm above its surface, and the hand was then drawn well away. Success did not come at the release or after the first 10 cm retreat, but 7 steps into a second retreat, while the empty hand was moving back and up.
1. Move the open hand above the banana, pointing down and turned to its grip yaw.
   before: Hand empty, base never driven. b: the measured banana; c: its centre; z 1.06: about 12 cm above its top; grip 0.8: fingers open.
   code:
       b=robot.measure('banana');print(b)
       c=b.center
       print(robot.goto((c[0],c[1],1.06),pitch=90,yaw=b.grip_yaw,roll=0,grip=0.8))
   after: Hand at (0.393, -0.019, 1.067), pitch 90, yaw 25. (step 29)
2. Measure again, go down, close with the light grip and lift.
   before: Hand open above the banana. z 0.930: counter height under the banana (0.932); by 0.12: lift of 12 cm.
   code:
       b=robot.measure(b);print(b)
       c=b.center
       print(robot.goto((c[0],c[1],0.930),pitch=90,yaw=b.grip_yaw))
       g=robot.gripper('light');print(g)
           print(robot.goto(by=(0,0,0.12)))
   after: Holding at about 3.4 cm width; hand at (0.398, -0.019, 1.046). (step 71)
3. Raise the hand in front of the shelf, tilting it forward on the way.
   before: Banana held above the counter. x 0.33, 0.36: short of the shelf; z 1.25: on the way up; z 1.54: about 12 cm above the shelf surface; y 0.08: near the target y; yaw 0: facing the shelf.
   code:
       print(robot.goto((0.33,0.03,1.25),pitch=65,yaw=0))
       print(robot.goto((0.36,0.08,1.54),pitch=40,yaw=0))
   after: Hand at (0.359, 0.079, 1.535), pitch 41, still holding. (step 124)
   why: Dry runs at x 0.65, z 1.47 were reachable at pitch 0 and 30, but not at 45 or 60.
4. Move slowly forward over the shelf, then lower.
   before: Banana held in front of the shelf, above its surface. x 0.60-0.62, y 0.10: over the shelf, about 10 cm nearer and 13 cm to the side of the shrimp; z 1.54, then 1.485: about 12, then 7 cm above the shelf surface.
   code:
       print(robot.goto((0.60,0.10,1.54),pitch=35,yaw=0,speed=0.15))
       m=robot.goto((0.62,0.10,1.485),pitch=35,yaw=0,speed=0.1);print(m)
   after: Hand at (0.620, 0.100, 1.484), pitch 35, still holding. (step 217)
5. Open the gripper and retreat back and up, twice.
   before: Banana held about 7 cm above the shelf surface. 0.8: open fingers; by: first 10 cm back and 8 cm up, then 15 cm back and 4 cm up.
   code:
       print(robot.gripper(0.8))
       print(robot.goto(by=(-0.10,0,0.08)))
       print(robot.goto(by=(-0.15,0,0.04)))
   after: Open at step 226; hand at (0.524, 0.099, 1.559) at step 243; the episode ended in success during the second retreat. (step 250)
