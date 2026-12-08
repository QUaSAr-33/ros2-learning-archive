#include <gtest/gtest.h>
#include "std_msgs/msg/string.hpp"

TEST(TestPublisherSuite, MessageFieldAssignment) {
  std_msgs::msg::String msg;
  msg.data = "Hello ROS2 Jazzy";
  EXPECT_EQ(msg.data, "Hello ROS2 Jazzy");
}
