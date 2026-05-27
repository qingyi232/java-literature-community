package com.literary.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@TableName("notification")
public class Notification {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private Long userId;        // 接收通知的用户
    private Long senderId;      // 发送者ID
    private Long targetId;      // 目标ID（文章/评论等）
    
    /**
     * 通知类型：
     * 1-点赞文章 2-点赞评论 3-评论文章 4-回复评论
     * 5-关注 6-收藏文章 7-系统通知
     */
    private Integer type;
    private String content;     // 通知内容
    private Integer isRead;     // 0-未读 1-已读
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
}
