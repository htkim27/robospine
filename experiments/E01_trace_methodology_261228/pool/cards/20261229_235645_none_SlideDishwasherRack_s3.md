### SlideDishwasherRack (179 steps)
Scene: Dishwasher with its door open and the top rack pulled out toward the robot, rack front edge measured at about x 0.23, z 0.56 (base at x -0.255 after backing off). With the hand pointing straight down, the push was blocked at x 0.348, before the rack was fully in.
Key: The closed hand pushed the rack straight in (+x) at about rack-rim height, first pointing straight down, then with the pitch going from 90 to 45 on the way to a deeper target. The episode ended during that second, tilted push.
1. Back the base away and shift it sideways to stand in front of the rack.
   before: Episode start, base at about (0, 0) heading 0, open door and extended rack ahead and to the right. Numbers: 0.25 m back, 0.35 m to the right, no turn; this puts the base at y -0.356, near the push line y -0.40.
   code:
       print(robot.drive(-0.25, -0.35, 0))
   after: Base at (-0.255, -0.356), heading 0. (step 32)
2. Bring the closed hand, pointing straight down, in front of the rack's front edge.
   before: Base at (-0.255, -0.356). Numbers: x 0.16 is about 7 cm in front of the measured rack front (x 0.226); y -0.40 is the estimated rack middle (front-right corner y -0.618 plus 0.22); z 0.55 is about the measured rim height (0.560).
   code:
       m1 = robot.goto((0.16, -0.40, 0.55), pitch=90, yaw=0, roll=0, grip='close')
   after: Hand at (0.152, -0.402, 0.552), pitch 89, gripper closed. (step 101)
   why: Dry runs from this base found the start point in front of the rack unreachable at pitch 0 to 60, reachable at 75 and 90.
3. Push straight in with the hand still pointing down.
   before: Hand in front of the rack at x 0.152. Numbers: same y, z and pitch; x 0.45 is the deepest tested point reachable at pitch 90 (0.48 was not).
   code:
       m2 = robot.goto((0.45, -0.40, 0.55), pitch=90, yaw=0, roll=0)
   after: Blocked at (0.348, -0.402, 0.544), pitch 84, about 10 cm short of the target; episode not yet over. (step 135)
4. Back the hand off to release the pressure.
   before: Hand pressing at x 0.348. Numbers: x 0.26 is about 9 cm back; same y, z and pitch.
   code:
       m0 = robot.goto((0.26, -0.40, 0.55), pitch=90, yaw=0, roll=0)
   after: Hand free at (0.264, -0.400, 0.549), pitch 89. (step 148)
   why: The straight-down push had been blocked.
5. Push in again, deeper, tilting the hand to pitch 45 in the same move.
   before: Hand at x 0.264, pitch 89. Numbers: x 0.50 is about 27 cm past the measured starting rack front; same y and z; pitch 45 is a tilt whose end point passed the dry run.
   code:
       m = robot.goto((0.50, -0.40, 0.55), pitch=45, yaw=0, roll=0)
   after: Success reported during this move; the final hand position is not recorded. (step 179)
   why: Pitch 90 was blocked at x 0.348 and cannot reach x 0.50. Pitch 45 reaches 0.50 but not 0.35, so the tilt was made in one move without a stop at 0.35.
