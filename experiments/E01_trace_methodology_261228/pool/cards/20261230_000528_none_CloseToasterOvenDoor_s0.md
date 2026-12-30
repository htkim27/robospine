### CloseToasterOvenDoor (400 steps)
Scene: Toaster oven on a counter (top z 0.92, front edge x 0.13), its door hinged at the bottom and lying open, almost level, towards the robot. Hinge at x 0.435, z 0.985; handle at the front edge, x 0.18, z 0.98, y -0.13 to 0.15, leaving only a few cm beneath it.
Key: Closed fingers hooked well under the door, about 2 cm deeper than in the failed try, lifted it along an arc around the hinge. The base then drove forward with the raised hand held in place, and success came during that drive.
1. Set the base back and bring the closed fingers in front of the door, then down to just above the counter.
   before: Base at x -0.438, door open, hand above it, fingers already closed (grip='close' in an earlier goto). -0.062 puts the base about 0.94 m before the hinge. x 0.10 / 0.095: 8 cm before the handle; y 0: near the door's middle; z 1.06: 8 cm above the handle; z 0.945: 3.5 cm below it.
   code:
       print(robot.drive(-0.062,0,0))
       kw=dict(pitch=33,yaw=0,roll=0)
       print(robot.goto((0.10,0,1.06),**kw))
       print(robot.goto((0.095,0,0.945),**kw))
   after: Base at x -0.504; hand at (0.096, 0.002, 0.950), pitch 33. (step 264)
   why: Pitch 0 was not reachable at this height in dry runs; steeper pitches were.
2. Slide the fingers slowly under the handle and door.
   before: Hand in front of the door, below handle height. x 0.212: about 3 cm past the handle towards the hinge; z 0.937: about 1.5 cm above the counter.
   code:
       m=robot.goto((0.212,0,0.937),speed=0.15,**kw);print(m)
   after: Hand at (0.203, 0.000, 0.932), under the door. (step 285)
   why: In the first try the hand went only to x 0.182 and lifted at radius 0.255; the door was later found fallen open.
3. Lift the door slowly in small steps along an arc around the hinge.
   before: Fingers under the door. wp(a,r,o): a = door angle in degrees; 0.435, 0.985 = hinge x, z; r = distance from the hinge, 0.225 being 3 cm less than the handle's 0.255; o = hand's offset below the door plane, shrinking from 4.5 to 2.2 cm as the door rises.
   code:
       def wp(a,r,o):
           a=math.radians(a); return (0.435-r*math.cos(a)-o*math.sin(a),0,0.985+r*math.sin(a)-o*math.cos(a))
       m=robot.goto(wp(15,.225,.045),speed=.15,**kw);print(m)
       for a,o in ((30,.035),(46,.022)):
           m=robot.goto(wp(a,.225,o),speed=.2,**kw);print(m)
   after: Hand at (0.262, 0.000, 1.122); door judged from the pictures to be up at about 45°. (step 360)
   why: The first lift, with r 0.255 and o 0.03, lost the door.
4. Lift further, to the 63° point of the arc.
   before: Door at about 45° on the fingers. Same wp: r 0.22, o 0.005, so the hand is almost in the door plane.
   code:
       m=robot.goto(wp(63,.22,.005),speed=.2,**kw);print(m)
   after: Hand at (0.330, 0.000, 1.167), stopped 11 mm short of the target. (step 387)
5. Drive the base forward so the raised hand pushes the door shut.
   before: Base at x -0.504, hand about 10 cm before the hinge in x and 18 cm above it. 0.12: slightly more than that 10 cm.
   code:
       print(robot.drive(0.12,0,0))
   after: Success reported 13 steps into the drive. (step 400)
   why: In the first try, with the base at -0.563, the arm move to 72° was refused because the arm would be almost straight.
