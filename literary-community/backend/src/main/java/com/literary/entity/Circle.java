package com.literary.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@TableName("circle")
public class Circle {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private String name;        // 圈子名称
    private String description; // 圈子描述
    private String icon;        // 圈子图标
    private String coverImage;  // 封面图
    
    private Long creatorId;     // 创建者ID
    private Integer memberCount;    // 成员数
    private Integer articleCount;   // 文章数
    
    private Integer status;  // 0-禁用 1-正常
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
    
    @TableField(fill = FieldFill.INSERT_UPDATE)
    private LocalDateTime updateTime;
    
    @TableLogic
    private Integer deleted;
}
