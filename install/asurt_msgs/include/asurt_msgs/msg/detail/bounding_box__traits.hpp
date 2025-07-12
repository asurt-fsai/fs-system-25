// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from asurt_msgs:msg/BoundingBox.idl
// generated code does not contain a copyright notice

#ifndef ASURT_MSGS__MSG__DETAIL__BOUNDING_BOX__TRAITS_HPP_
#define ASURT_MSGS__MSG__DETAIL__BOUNDING_BOX__TRAITS_HPP_

#include "asurt_msgs/msg/detail/bounding_box__struct.hpp"
#include <rosidl_runtime_cpp/traits.hpp>
#include <stdint.h>
#include <type_traits>

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<asurt_msgs::msg::BoundingBox>()
{
  return "asurt_msgs::msg::BoundingBox";
}

template<>
inline const char * name<asurt_msgs::msg::BoundingBox>()
{
  return "asurt_msgs/msg/BoundingBox";
}

template<>
struct has_fixed_size<asurt_msgs::msg::BoundingBox>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<asurt_msgs::msg::BoundingBox>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<asurt_msgs::msg::BoundingBox>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // ASURT_MSGS__MSG__DETAIL__BOUNDING_BOX__TRAITS_HPP_
