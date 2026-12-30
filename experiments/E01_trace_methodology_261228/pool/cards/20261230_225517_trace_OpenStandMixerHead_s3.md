### OpenStandMixerHead (245 steps)
Scene: A stand mixer stood sideways to the robot: the head's free end pointed left (+y), with the hinge taken to be on the right (-y). The underside of the tip was at (0.278, 0.108, 1.169) and the bowl's front rim at (0.290, 0.022, 1.060), leaving a gap under the tip for closed fingers.
Key: Closed fingers under the free end of the head pushed up along an arc about a front-to-back axis at the hinge side. The episode ended in success during this push; no button or knob was touched, and the final head angle was not recorded.
1. Back the base away from the counter.
   before: Base at its start pose, facing the mixer. -0.12: 12 cm straight back.
   code:
       print(robot.drive(-0.12,0,0))
   after: Base at (-0.125, 0.000), heading 0. (step 16)
2. Close the gripper and bring the hand in front of the head's free end.
   before: Hand not yet at the mixer. x 0.14: about 14 cm in front of the tip underside; y: about 3 cm from the tip towards the hinge; z 1.27: 10 cm above the tip underside; pitch 35, yaw 0: pointing forward, tilted.
   code:
       y=.075
       print(robot.goto((0.14,y,1.27),pitch=35,yaw=0,roll=0,grip='close'))
   after: Hand at (0.140, 0.070, 1.263), pitch 37, fingers closed. (step 35)
3. Lower the hand in front of the head, then slide it slowly under the free end.
   before: Hand in front of and above the tip underside. Waypoints: 9 cm in front and 3 cm above it; 6 cm in front and 2.5 cm below it; then at its x, 4.5 cm below it. y .08: 3 cm from the tip towards the hinge.
   code:
       for q in [((.19,.08,1.2),35),((.22,.08,1.145),35),((.275,.08,1.125),30)]:
           m=robot.goto(q[0],pitch=q[1],yaw=0,roll=0,speed=.15);print(m)
   after: Hand at (0.272, 0.079, 1.123), pitch 29, under the head; arm near a joint limit. (step 79)
4. Slide the fingers about 2 cm deeper under the head.
   before: Hand under the head at x 0.272. x .297: 2 cm beyond the measured tip underside; y .085: 2 cm from the tip towards the hinge; z 1.127: 4 cm below the underside.
   code:
       print(robot.goto((.297,.085,1.127),pitch=27,speed=.15))
   after: Hand at (0.291, 0.085, 1.121), pitch 27. (step 88)
5. Push the head up along an arc around its hinge.
   before: Closed fingers under the free end. (.29,-.13,1.16): estimated hinge point, with x at the fingers, y about 24 cm right of the tip (near the measured button and knob, y -0.12 to -0.15), z about the tip underside's height; axis x: front to back; 80: degrees upward.
   code:
       r=robot.push_arc((.29,-.13,1.16),80,axis='x');print(r)
   after: Episode ended in success during the push, before it returned a result. (step 245)
