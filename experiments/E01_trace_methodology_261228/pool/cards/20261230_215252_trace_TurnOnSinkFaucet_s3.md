### TurnOnSinkFaucet (584 steps)
Scene: A faucet with a high arched spout and a small upright lever, its tip about 5 cm above its pivot. The lever is about 0.70 m ahead of the starting base and almost straight in front of it, with free space for the hand on its right (-y).
Key: The lever was gripped from the right, turned toward the robot (-x) about the left-right axis, and drawn further toward the robot and down. The episode ended during the next move, a 5 cm pull to the right (-y) with the gripper still closed; the arc and the pull toward the robot had not ended it. The record does not show whether the sideways pull moved the lever or only let it go.
1. Drive the base forward and to the right of the faucet.
   before: Base at (0, 0) heading 0, arm at home, lever upright at about (0.695, -0.045, 1.012). The numbers are metres forward and left (negative = right).
   code:
       d = robot.drive(forward=0.10, left=-0.30, turn=0)
   after: The base was blocked early, at (0.026, -0.133) heading 0. The lever was within reach from there, and the base stayed there to the end. (step 14)
2. Reach the lever from the right with an open hand and close on its upper part.
   before: Hand free near the faucet. The lever had already been moved by an earlier grasp and pushes. target: x and y of the lever, z about 4 cm above the pivot; stage: the same height, 6.5 cm to the right (-y). yaw 90 points the hand left (+y).
   code:
       stage = (0.690, -0.11, 1.025)
       target = (0.688, -0.045, 1.025)
       m1 = robot.goto(stage, pitch=20, yaw=90, roll=0, grip='open')
           m2 = robot.goto(target, pitch=20, yaw=90, roll=0, speed=0.1)
           g = robot.gripper('close')
   after: Hand at (0.687, -0.047, 1.025), holding something about 2.9 cm wide. (step 439)
   why: Pushing with the closed hand, down, toward the robot and away from it, was blocked each time without success.
3. Turn the held lever toward the robot in an arc about its pivot.
   before: Lever held. pivot: the measured hub at the lever's foot; axis y: the left-right line; a negative angle brings the top toward the robot (-x) and down. The first angle, -75, was the one executed.
   code:
       pivot = (0.690, -0.035, 0.984)
       for ang in [-75, -70, -65]:
               a1 = robot.arc(pivot, ang, axis='y', speed=0.08)
   after: Stopped 14 mm short at (0.654, -0.045, 1.003), roll -73, near a joint limit; finger gap 2.3 cm. No success yet. (step 528)
   why: An arc of -90 was not reachable from this base position; -75 was.
4. Pull the lever further toward the robot and down, with less roll.
   before: Hand at (0.654, -0.045, 1.003), still gripping. The target is about 3 cm nearer the robot and 3 cm lower, at the same y; roll goes back from -73 to -50.
   code:
       m1 = robot.goto((0.625, -0.045, 0.970), pitch=15, yaw=75, roll=-50, speed=0.1)
   after: Stopped 23 mm short at (0.634, -0.046, 0.991); finger gap grew to 3.7 cm. No success yet. (step 560)
   why: A similar pull that kept the arc's roll of about -76 was refused as unreachable from that arm pose.
5. Pull the hand to the right without opening the gripper.
   before: Hand at (0.634, -0.046, 0.991), fingers 3.7 cm apart around what they held. The target is the previous one moved 5 cm to the right (-y).
   code:
       m2 = robot.goto((0.625, -0.095, 0.970), pitch=15, yaw=75, roll=-50, speed=0.1)
   after: The episode ended in success during this move. (step 584)
