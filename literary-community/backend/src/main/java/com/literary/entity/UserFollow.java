package com.literary.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@TableName("user_follow")
public class UserFollow {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private Long userId;        // 关注者
    private Long followUserId;  // 被关注者
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
}
