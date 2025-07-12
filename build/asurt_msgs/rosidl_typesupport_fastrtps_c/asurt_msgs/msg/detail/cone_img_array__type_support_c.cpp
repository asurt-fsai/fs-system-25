// generated from rosidl_typesupport_fastrtps_c/resource/idl__type_support_c.cpp.em
// with input from asurt_msgs:msg/ConeImgArray.idl
// generated code does not contain a copyright notice
#include "asurt_msgs/msg/detail/cone_img_array__rosidl_typesupport_fastrtps_c.h"


#include <cassert>
#include <limits>
#include <string>
#include "rosidl_typesupport_fastrtps_c/identifier.h"
#include "rosidl_typesupport_fastrtps_c/wstring_conversion.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "asurt_msgs/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "asurt_msgs/msg/detail/cone_img_array__struct.h"
#include "asurt_msgs/msg/detail/cone_img_array__functions.h"
#include "fastcdr/Cdr.h"

#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-parameter"
# ifdef __clang__
#  pragma clang diagnostic ignored "-Wdeprecated-register"
#  pragma clang diagnostic ignored "-Wreturn-type-c-linkage"
# endif
#endif
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

#include "asurt_msgs/msg/detail/cone_img__functions.h"  // imgs

// forward declare type support functions
size_t get_serialized_size_asurt_msgs__msg__ConeImg(
  const void * untyped_ros_message,
  size_t current_alignment);

size_t max_serialized_size_asurt_msgs__msg__ConeImg(
  bool & full_bounded,
  size_t current_alignment);

const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, asurt_msgs, msg, ConeImg)();


using _ConeImgArray__ros_msg_type = asurt_msgs__msg__ConeImgArray;

static bool _ConeImgArray__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const _ConeImgArray__ros_msg_type * ros_message = static_cast<const _ConeImgArray__ros_msg_type *>(untyped_ros_message);
  // Field name: frame_id
  {
    cdr << ros_message->frame_id;
  }

  // Field name: object_count
  {
    cdr << ros_message->object_count;
  }

  // Field name: imgs
  {
    const message_type_support_callbacks_t * callbacks =
      static_cast<const message_type_support_callbacks_t *>(
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(
        rosidl_typesupport_fastrtps_c, asurt_msgs, msg, ConeImg
      )()->data);
    size_t size = ros_message->imgs.size;
    auto array_ptr = ros_message->imgs.data;
    cdr << static_cast<uint32_t>(size);
    for (size_t i = 0; i < size; ++i) {
      if (!callbacks->cdr_serialize(
          &array_ptr[i], cdr))
      {
        return false;
      }
    }
  }

  return true;
}

static bool _ConeImgArray__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  _ConeImgArray__ros_msg_type * ros_message = static_cast<_ConeImgArray__ros_msg_type *>(untyped_ros_message);
  // Field name: frame_id
  {
    cdr >> ros_message->frame_id;
  }

  // Field name: object_count
  {
    cdr >> ros_message->object_count;
  }

  // Field name: imgs
  {
    const message_type_support_callbacks_t * callbacks =
      static_cast<const message_type_support_callbacks_t *>(
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(
        rosidl_typesupport_fastrtps_c, asurt_msgs, msg, ConeImg
      )()->data);
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);
    if (ros_message->imgs.data) {
      asurt_msgs__msg__ConeImg__Sequence__fini(&ros_message->imgs);
    }
    if (!asurt_msgs__msg__ConeImg__Sequence__init(&ros_message->imgs, size)) {
      return "failed to create array for field 'imgs'";
    }
    auto array_ptr = ros_message->imgs.data;
    for (size_t i = 0; i < size; ++i) {
      if (!callbacks->cdr_deserialize(
          cdr, &array_ptr[i]))
      {
        return false;
      }
    }
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_asurt_msgs
size_t get_serialized_size_asurt_msgs__msg__ConeImgArray(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ConeImgArray__ros_msg_type * ros_message = static_cast<const _ConeImgArray__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // field.name frame_id
  {
    size_t item_size = sizeof(ros_message->frame_id);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name object_count
  {
    size_t item_size = sizeof(ros_message->object_count);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name imgs
  {
    size_t array_size = ros_message->imgs.size;
    auto array_ptr = ros_message->imgs.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);

    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += get_serialized_size_asurt_msgs__msg__ConeImg(
        &array_ptr[index], current_alignment);
    }
  }

  return current_alignment - initial_alignment;
}

static uint32_t _ConeImgArray__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_asurt_msgs__msg__ConeImgArray(
      untyped_ros_message, 0));
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_asurt_msgs
size_t max_serialized_size_asurt_msgs__msg__ConeImgArray(
  bool & full_bounded,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;
  (void)full_bounded;

  // member: frame_id
  {
    size_t array_size = 1;

    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: object_count
  {
    size_t array_size = 1;

    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: imgs
  {
    size_t array_size = 0;
    full_bounded = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);


    for (size_t index = 0; index < array_size; ++index) {
      current_alignment +=
        max_serialized_size_asurt_msgs__msg__ConeImg(
        full_bounded, current_alignment);
    }
  }

  return current_alignment - initial_alignment;
}

static size_t _ConeImgArray__max_serialized_size(bool & full_bounded)
{
  return max_serialized_size_asurt_msgs__msg__ConeImgArray(
    full_bounded, 0);
}


static message_type_support_callbacks_t __callbacks_ConeImgArray = {
  "asurt_msgs::msg",
  "ConeImgArray",
  _ConeImgArray__cdr_serialize,
  _ConeImgArray__cdr_deserialize,
  _ConeImgArray__get_serialized_size,
  _ConeImgArray__max_serialized_size
};

static rosidl_message_type_support_t _ConeImgArray__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ConeImgArray,
  get_message_typesupport_handle_function,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, asurt_msgs, msg, ConeImgArray)() {
  return &_ConeImgArray__type_support;
}

#if defined(__cplusplus)
}
#endif
