### PickPlaceSinkToCounter (198 steps)
Scene: The orange lay in the sink in front of the robot (centre 0.46 m ahead, 0.11 m right, resting on z 0.77). The plate was on the counter further right (0.32 m ahead, 0.55 m right, top at z 0.94) and could not be measured from the start position.
Key: The orange was held in a light top-down grip, carried over the plate's measured centre, lowered and released. Success did not come at the release or during the 17 cm rise to z 1.11, but 11 steps into the following home() move, while the arm was retracting.
1. Move the open hand above the orange, pointing straight down.
   before: Base at its start position, hand empty. ox, oy: measured centre of the orange; orange.top + 0.10: 10 cm above its top; yaw: its measured grip_yaw (85°).
   code:
       ox, oy, oz = orange.center
       yaw = orange.grip_yaw if orange.grip_yaw is not None else 0
       m1 = robot.goto((ox, oy, orange.top + 0.10), pitch=90, yaw=yaw, grip='open')
   after: Hand at (0.459, -0.110, 0.909), open above the orange. (step 42)
2. Remeasure the orange, descend and close with a light grip.
   before: Open hand about 10 cm above the orange. on_z: measured height of the surface under the orange (0.769); grasp_z: 5 mm above it.
   code:
       ox, oy, oz = o2.center
       yaw = o2.grip_yaw if o2.grip_yaw is not None else yaw
       grasp_z = o2.on_z + 0.005
       m2 = robot.goto((ox, oy, grasp_z), pitch=90, yaw=yaw)
       g = robot.gripper('light')
   after: Hand stopped at z 0.782; grip reports holding, about 7.2 cm wide. (step 77)
3. Lift the orange straight up out of the sink.
   before: Orange held in the sink. ox, oy: the grasp position; 1.05: a height about 11 cm above the plate's top (0.939, measured later).
   code:
       m3 = robot.goto((ox, oy, 1.05), pitch=90, yaw=yaw)
   after: Hand at (0.459, -0.109, 1.043). (step 104)
4. Drive the base sideways to the right towards the plate, then measure the plate.
   before: Orange held at z 1.04, base at its start position. -0.45: 0.45 m to the right, which brings the base to within about 10 cm of the plate's y.
   code:
       d = robot.drive(0, -0.45, 0)
       plate = robot.measure('blue white plate')
       px, py, pz = plate.center
   after: Base at (-0.001, -0.458); plate measured in 3 views at (0.322, -0.553), top 0.939. (step 137)
   why: From the start position the plate was outlined in only one camera, without depth, so it could not be located.
5. Move above the plate, lower and open the gripper.
   before: Orange held, base beside the plate. px, py: measured plate centre; plate.top + 0.15 and + 0.045: hand 15 cm, then 4.5 cm above the plate's top; yaw 89: the grasp yaw, kept.
   code:
       m1 = robot.goto((px, py, plate.top + 0.15), pitch=90, yaw=89)
       m2 = robot.goto((px, py, plate.top + 0.045), pitch=90, yaw=89)
       g = robot.gripper('open')
   after: Released with the hand at (0.320, -0.552, 0.989); gripper open. Episode not yet ended. (step 171)
6. Raise the hand off the plate, then retract the arm home.
   before: Gripper open at the plate. px, py: plate centre; plate.top + 0.18: hand 18 cm above the plate's top.
   code:
       m3 = robot.goto((px, py, plate.top + 0.18), pitch=90, yaw=89)
       h = robot.home()
   after: Hand rose to z 1.113 (step 187) without ending the episode; success came during home(). (step 198)
   why: The straight rise alone did not end the episode; the further retraction did.
