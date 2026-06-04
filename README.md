# ROS 2 Collision Safety Guard Node System
   
This repository contains a standalone ROS 2 Humble package written in Python that implements a real-time collision prevention guard using publisher/subscriber communication.

## ⚙️ Prerequisites
* Ubuntu 22.04 LTS (WSL 2)
* ROS 2 Humble Hawksbill
* Python 3.10+

## 🚀 How to Build and Run
1. Create a workspace directory and navigate to the `src` folder:
   \`\`\`bash
   mkdir -p ~/ros2_ws/src
   cd ~/ros2_ws/src
   \`\`\`
2. Clone this repository directly into the `src` folder:
   \`\`\`bash
   git clone https://github.com/duadelhath22-creator/collision-safety-system.git collision_system
   \`\`\`
3. Build and source the workspace:
   \`\`\`bash
   cd ~/ros2_ws
   colcon build --packages-select collision_system
   source install/setup.bash
   \`\`\`
4. Run the publisher node in Terminal 1:
   \`\`\`bash
   ros2 run collision_system radar
   \`\`\`
5. Run the subscriber node in Terminal 2:
   \`\`\`bash
   ros2 run collision_system guard
   \`\`\`

## 📊 Expected Output logs
When both nodes are running simultaneously, the telemetry values are processed and logged to the terminal as shown below:

**Terminal 1 (Radar Sensor Node):**
\`\`\`text
[INFO] [radar_sensor]: Started.
[INFO] [radar_sensor]: Published Radar Distance: 1.84 m
[INFO] [radar_sensor]: Published Radar Distance: 0.72 m
[INFO] [radar_sensor]: Published Radar Distance: 0.21 m
\`\`\`

**Terminal 2 (Collision Guard Safety Node):**
\`\`\`text
[INFO] [collision_guard]: Started.
[INFO] [collision_guard]: 🟢 PATH CLEAR. Distance: 1.84 m
[WARN] [collision_guard]: 🟡 SLOW DOWN! Obstacle detected: 0.72 m
[FATAL] [collision_guard]: 🔴 EMERGENCY BRAKE! Obstacle too close: 0.21 m
\`\`\`
