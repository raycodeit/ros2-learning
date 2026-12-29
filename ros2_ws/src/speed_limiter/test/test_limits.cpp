#include <gtest/gtest.h>

#include "speed_limiter/limits.hpp"

using speed_limiter::clamp_speed;

TEST(ClampSpeed, LeavesSafeValuesAlone)
{
  EXPECT_DOUBLE_EQ(clamp_speed(0.3, 0.5), 0.3);
}

TEST(ClampSpeed, LimitsBothDirections)
{
  EXPECT_DOUBLE_EQ(clamp_speed(9.0, 0.5), 0.5);
  EXPECT_DOUBLE_EQ(clamp_speed(-9.0, 0.5), -0.5);
}