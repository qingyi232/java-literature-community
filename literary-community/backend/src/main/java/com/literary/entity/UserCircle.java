package com.literary.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@TableName("user_circle")
public class UserCircle {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private Long userId;
    private Long circleId;
    private Integer role;  // 0-普通成员 1-管理员 2-创建者
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
}
