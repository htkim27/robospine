### CloseToasterOvenDoor (216 steps)
Scene: Toaster oven straight ahead of the robot, its door lowered to roughly horizontal: handle at about (0.272, -0.009, 0.956), hinge on the far side at about x 0.449, z 0.965. The base started too close for the arm to reach low in front of the door with a forward-pointing hand.
Key: With the base backed off 25 cm, the closed, empty gripper at pitch 45 went in at handle height, then up and forward in an arc towards the hinge side, pushing without a grasp. The episode ended during the forward move to (0.42, -0.01, 1.15), 9 steps after the hand had reached (0.326, -0.015, 1.113).
1. Back the base away from the oven.
   before: Base at (-0.006, -0.001), heading 0; gripper closed and empty at (0.252, -0.008, 1.118) after a failed grasp. -0.25: 25 cm straight back, to make room for the hand in front of the door.
   code:
       d = robot.drive(forward=-0.25)
   after: Base at (-0.264, 0.000), heading 0. (step 106)
   why: From the original base position, points low in front of the door were unreachable at pitch 0, 20 and 30. The earlier top-down handle grasp was blocked 6 cm high, and the door slipped out during the arc.
2. Bring the closed gripper in front of the door at handle height.
   before: Base backed off, gripper closed. x: about 9 cm nearer the robot than the handle; y: handle centre; z: handle centre height. chosen_p = 45, yaw 0: hand points forward and down.
   code:
       ('pre',   (0.18, -0.01, 0.95)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: Hand at (0.182, -0.003, 0.958), pitch 46. (step 156)
   why: Of pitches 0, 15, 25, 35 and 45, only 45 passed the dry run for the whole path from this base position.
3. Move forward at the same height towards the door's front edge.
   before: Hand in front of the door. x: about 3 cm nearer the robot than the handle, level with the front corner measured at x 0.242; y, z unchanged.
   code:
       ('under', (0.24, -0.01, 0.95)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: Hand stopped 22 mm short at (0.240, -0.032, 0.948), possibly touching something; the next move still worked. (step 171)
4. Raise the hand, then move it up and forward along an arc about the hinge.
   before: Hand at the front edge at handle height. up1: about 8 cm above the handle, x near it; up2: about 16 cm above the hinge height and 12 cm short of the hinge in x.
   code:
       ('up1',   (0.26, -0.01, 1.04)),
       ('up2',   (0.33, -0.01, 1.12)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: Both reached; hand at (0.326, -0.015, 1.113), pitch 45. (step 207)
5. Push forward towards the oven to shut the door.
   before: Hand at up2. x: about 3 cm short of the hinge; z: about 18 cm above the hinge.
   code:
       ('shut1', (0.42, -0.01, 1.15)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: Success was reported during this move, before it finished. (step 216)
