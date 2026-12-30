### PickPlaceToasterToCounter (414 steps)
Scene: A toast slice stood on edge in a toaster slot, its top about 1 cm above the rim, its plane running away from the robot (along x), with an upper cabinet above. A white plate lay on the counter, nearer the robot and to its right (plate centre about 0.32, -0.16; toast about 0.58, 0.044).
Key: The toast was pinched by its top edge with a tilted, narrowly opened hand, freed by levelling the hand while rising, laid flat on the plate with the hand rolled 90°, and released. Success did not come at the release or the first 10 cm retreat, but while the empty hand was moving on to home.
1. Pinch the front part of the toast's top edge with the hand pitched 50° and the gripper opened narrowly.
   before: Base at (0, 0), not moved; hand in front of and above the slot, pitch 50. Toast top edge measured from (0.546, 0.044, 1.121) to (0.621, 0.045, 1.129). x 0.57: about 2.5 cm past the near top corner; y 0.042: toast's mid-plane; z 1.145: about 2 cm above the top; z 1.107: about 1.5 cm below it.
   code:
       print(robot.goto((0.555,0.042,1.145),pitch=50,yaw=0,grip=0.29))
       m=robot.goto((0.57,0.042,1.107),pitch=50,yaw=0,speed=0.1);print(m)
       g=robot.gripper('close');print(g)
   after: Hand at (0.570, 0.043, 1.110), holding something 1.8 cm wide. (step 110)
   why: With grip=0.38 the hand stopped 15 mm above its target; with 0.29 it got down to z 1.111. An earlier move with the hand pointing straight down (pitch 90) was blocked on the way.
2. Lift slowly straight up.
   before: Toast held in the slot, hand at z 1.110, pitch 50. 0.05: lift in metres.
   code:
       m=robot.goto(by=(0,0,0.05),speed=0.08);print(m)
   after: Hand at (0.569, 0.043, 1.154), still holding; toast raised about 4 cm but not yet out. (step 128)
3. Keep rising while levelling the hand from pitch 50 to 20 in small stages.
   before: Hand at (0.560, 0.043, 1.158), pitch 49, stuck under the cabinet with the toast partly out. x, y: the hand's present position; z: rises 5 cm in four stages.
   code:
       for z,p in ((1.165,40),(1.18,32),(1.20,24),(1.215,20)):
           m=robot.goto((0.56,0.043,z),pitch=p,yaw=0,speed=0.12);print(m)
           if not m.ok: break
   after: Hand at (0.560, 0.045, 1.212), pitch 20, still holding; toast almost out. (step 204)
   why: At pitch 50, both rising while pulling back and rising straight up were blocked at z about 1.158; with the pitch falling, every stage went through.
4. Lift clear of the rim, pull back from under the cabinet, then swing towards the plate.
   before: Hand at (0.560, 0.045, 1.212), pitch 20. Points: about 4 cm higher at the same x; 16 cm back at the same height; near the plate's x, partway to its y, about 28 cm above it.
   code:
       for a in ((0.555,0.044,1.25),(0.40,0.03,1.25),(0.32,-0.08,1.22)):
           m=robot.goto(a,pitch=20,yaw=0);print(m)
           if not m.ok: break
   after: Toast fully out and held; hand at (0.324, -0.076, 1.219), pitch 20. (step 252)
5. Back the base up 0.2 m, then roll the hand 90° above the plate so the toast lies flat.
   before: Base at (0, 0), hand at (0.324, -0.076, 1.219). ok = (90, 35): the roll and pitch that dry runs found reachable. x 0.26: 5.5 cm short of the measured plate centre (0.315, -0.159), as the toast sticks out ahead of the fingers; y: plate centre; z 1.12: about 18 cm above the plate.
   code:
       print(robot.drive(forward=-0.2))
           print(robot.goto((0.26,-0.159,1.12),pitch=ok[1],yaw=0,roll=ok[0]))
   after: Base at x -0.209; hand at (0.258, -0.157, 1.118), pitch 34, roll 87, still holding. (step 311)
   why: From the old base position, dry runs at pitch 30 and 45 could not get down to z 1.0 over the plate; after backing up, pitch 35 to 55 reached z 0.985.
6. Lower the flat toast to the plate.
   before: Hand at (0.258, -0.157, 1.118). x 0.277: about 4 cm short of the plate centre first measured; y: plate centre; z 1.03, then 0.985: about 4 cm above the plate's top (0.944).
   code:
       m=robot.goto((0.277,-0.159,1.03),pitch=35,yaw=0,roll=90);print(m)
       m=robot.goto((0.277,-0.159,0.985),pitch=35,yaw=0,roll=90,speed=0.1);print(m)
   after: Hand at (0.273, -0.151, 0.982), still holding; toast judged to touch the plate about 3 cm short of its middle. (step 350)
7. Raise about 1 cm, shift forward about 4 cm and open the gripper.
   before: Hand at (0.273, -0.151, 0.982). Plate centre re-measured at x 0.330. x 0.312: about 2 cm short of it; y: plate centre; z 1.0 and 0.988: just above the height of first contact.
   code:
       print(robot.goto((0.275,-0.158,1.0),pitch=35,yaw=0,roll=90))
       m=robot.goto((0.312,-0.158,0.988),pitch=35,yaw=0,roll=90,speed=0.12);print(m)
       print(robot.gripper(0.6))
   after: Hand at (0.311, -0.161, 0.994), gripper open 0.60; episode still running. (step 378)
8. Back the empty hand away and up, then send it home.
   before: Gripper open around the toast at (0.311, -0.161, 0.994). by: 10 cm back towards the robot and 7 cm up.
   code:
       print(robot.goto(by=(-0.10,0,0.07)))
       print(robot.home())
   after: The retreat reached (0.213, -0.157, 1.052) at step 396 with the episode still running; success came 18 steps later, during the move home. (step 414)
   why: Neither the release nor the first retreat ended the episode; the further move home did.
